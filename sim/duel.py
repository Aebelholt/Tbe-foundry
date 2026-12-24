"""Two-sided duel under Holtzman shields: what makes low-skill fights end?

Both fighters attack every round in initiative order. Options switch on the
rules sim/dune.py leaves out (Unbalance, Ferocity, Compel Surrender) and two
house fixes. All values live in sim/duel.toml; combat keys in sim/dune.toml.

    python3 sim/duel.py                 # writes sim/out/duel/report.md
    python3 sim/duel.py --trials 1000
"""
import argparse
import copy
import random
import statistics
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import dune  # noqa: E402
import run  # noqa: E402
import tbe  # noqa: E402


class Fighter:
    def __init__(self, skill, target, ferocity=None):
        self.skill, self.t, self.ferocity = skill, target, ferocity   # ferocity None = player, never yields
        self.off_balance = False
        self.half_tested = False
        self.big_wound = False

    def penalty(self, k):
        """Unbalance hits the next roll, whichever it is, then is gone."""
        p, self.off_balance = (k["unbalance_penalty"] if self.off_balance else 0), False
        return p

    @property
    def disadvantaged(self):
        return self.big_wound or self.t.prone or self.t.arm_useless or self.t.stunned or self.t.dropped

    def loses_turn(self):
        """A stunned head, the floor or a dropped blade each cost one turn (p.173)."""
        for state in ("stunned", "prone", "dropped"):
            if getattr(self.t, state):
                setattr(self.t, state, False)
                return True
        return False


def strike(a, d, w, press, opt, duel, cfg, rng):
    """One attack. Returns (d is out: None/'shock'/'dead'/'yield', wounded)."""
    k, rules, keys = duel["keys"], cfg["tbe"], cfg["keys"]
    edge = k["prone_bonus"] if d.t.prone else 0
    off_hand = k["off_hand_penalty"] if a.t.weapon_arm_useless else 0
    ar = tbe.resolve(tbe.d100(rng), a.skill + press + edge - off_hand - a.penalty(k), rules)
    dr = tbe.resolve(tbe.d100(rng), d.skill - d.penalty(k), rules)
    won, dos = tbe.opposed_attack(ar, dr)
    if not won:
        return None, False
    npc = d.ferocity is not None
    if opt["yield"] and npc and d.ferocity < 5 and dos >= 3 and d.disadvantaged:
        if not tbe.resolve(tbe.d100(rng), duel["npc"]["willpower"] - 10 * (min(dos, 9) // 3), rules).success:
            return "yield", False
        return None, False
    loc, pa, cs = tbe.choose_maneuvers(tbe.general_location(ar.roll % 10), ar, dos, d.t, w, cfg)
    wp = tbe.hit_wp(d.t, loc, w, dos, pa, cs, keys, rules)
    if wp <= 0:
        d.off_balance |= opt["unbalance"]
        return None, False
    impaired = tbe.apply_wound(d.t, loc, wp, rng, rules)
    d.big_wound |= wp >= 3
    if d.t.dead or d.t.shock or d.t.unconscious:
        return "dead" if d.t.dead else "shock", True
    half = d.t.total_wp >= d.t.death_threshold / 2 and not d.half_tested
    d.half_tested |= half
    if opt["yield"] and npc and (impaired or half) and rng.randint(1, 6) > d.ferocity:
        return "yield", True
    return None, True


def duel_once(match, opt, w, duel, cfg, rng):
    """Returns (rounds or None, 'pc'/'npc'/None, how)."""
    tn = duel["run"]["target"]
    pc = Fighter(match["pc"], dune.target(tn, cfg))
    pc.t.resolve_vs_shock = opt.get("pc_resolve", False)
    pc.t.wound_die = opt.get("pc_wound_die", 0)
    npc = Fighter(match["npc"], dune.target(tn, cfg), match["ferocity"])
    step = opt["press"] if max(match["pc"], match["npc"]) < opt.get("press_below", 1000) else 0
    quiet = 0
    for rnd in range(1, duel["run"]["max_rounds"] + 1):
        press = min(duel["keys"]["press_cap"], step * quiet)
        order = [(pc, npc, "pc"), (npc, pc, "npc")]
        if rng.random() < 0.5:
            order.reverse()
        wounded = False
        for a, d, who in order:
            if a.loses_turn():
                continue
            out, hurt = strike(a, d, w, press, opt, duel, cfg, rng)
            wounded |= hurt
            if out:
                return rnd, who, "dying" if out == "shock" and d.t.dying else out
            if d is pc and pc.t.total_wp >= opt.get("pc_yields_at", 9) * pc.t.death_threshold:
                return rnd, who, "yield"
        quiet = 0 if wounded else quiet + 1
    return None, None, None


def sweep(duel, cfg):
    rows = []
    for oname, opt in duel["option"].items():
        c = copy.deepcopy(cfg)
        c["keys"]["holtzman_cs_surcharge"] = opt["surcharge"]
        w = dune.weapon(duel["run"]["weapon"], c, 0)
        for m in duel["match"]:
            rng = random.Random(duel["run"]["seed"])
            res = [duel_once(m, opt, w, duel, c, rng) for _ in range(duel["run"]["trials"])]
            n, cap = len(res), duel["run"]["max_rounds"] + 1
            length = sorted(r or cap for r, _, _ in res)
            rows.append({"option": oname, "match": m["name"], "median": statistics.median(length),
                         "p90": length[int(n * .9)], "by10": sum(x <= 10 for x in length) / n,
                         "done": sum(x < cap for x in length) / n,
                         "pc_wins": sum(who == "pc" for _, who, _ in res) / n,
                         "pc_loses": sum(who == "npc" for _, who, _ in res) / n,
                         "dead": sum(who == "npc" and how == "dead" for _, who, how in res) / n,
                         "dying": sum(who == "npc" and how == "dying" for _, who, how in res) / n,
                         "yields": sum(how == "yield" for _, _, how in res) / n})
    return rows


def report(rows, duel):
    r, cap = duel["run"], duel["run"]["max_rounds"]
    L = [f"# Two-sided duel, {r['weapon']} against {r['target']} on both sides ({r['trials']} fights per cell)", "",
         f"Median and slowest-tenth rounds count unfinished fights as over {cap}. Options are in `sim/duel.toml`.", "",
         "| match | option | median rounds | slowest tenth | done by 10 | done by " + str(cap) + " | you win | you lose | you die outright | you're left Dying | ends in yielding |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda x: f"{cap}+" if x > cap else f"{x:g}"
    for m in duel["match"]:
        for x in rows:
            if x["match"] == m["name"]:
                L.append(f"| {x['match']} | {x['option']} | {f(x['median'])} | {f(x['p90'])} | {x['by10']:.0%} | {x['done']:.0%} "
                         f"| {x['pc_wins']:.0%} | {x['pc_loses']:.0%} | {x['dead']:.0%} | {x['dying']:.0%} | {x['yields']:.0%} |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int)
    ap.add_argument("--weapon")
    ap.add_argument("--out")
    a = ap.parse_args()
    with open(HERE / "duel.toml", "rb") as f:
        duel = tomllib.load(f)
    if a.trials:
        duel["run"]["trials"] = a.trials
    duel["run"]["weapon"] = a.weapon or duel["run"]["weapon"]
    text = report(sweep(duel, run.load(str(HERE / "dune.toml"))), duel)
    out = Path(a.out or HERE.parent / duel["run"]["out_dir"])
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
