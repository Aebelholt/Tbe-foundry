"""Dune on TBE: melee duels, Holtzman shields and Circumvent Shield.

One attacker, one defender, one attack per round (as sim/run.py). The
defender parries with a skill equal to the attacker's (a duel of equals)
unless [defender] parry is a number; ranged attacks are Dodged.
Every value lives in sim/dune.toml.

    python3 sim/dune.py
    python3 sim/dune.py --trials 2000 --set run.cs_extra=[0,2,4]
"""
import argparse
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import run  # noqa: E402  (load, summarise, fmt, table, apply_override)
import tbe  # noqa: E402


def weapon(name, cfg, cs_extra):
    w = dict(cfg["weapon"][name])
    w.setdefault("armor_mod", 0)
    w.setdefault("ammo_dice", 0)
    w.setdefault("blast", 0)
    w["cs_cost"] = w["cs_cost"] + cs_extra
    w["bonus"] = 0 if w["melee"] else cfg["keys"]["firearm_bonus"]
    return w


def target(name, cfg):
    d, t = cfg["defender"], cfg["target"][name]
    return tbe.Target(toughness=d["toughness"], death_threshold=d["death_threshold"],
                      endurance=d["endurance"], worn_ap=dict(t.get("armor", {})),
                      resolve_vs_shock=d["resolve_vs_shock"], shield_ap=t.get("shield_ap", 0),
                      holtzman=tuple(t.get("holtzman", ())))


def defence(w, skill, cfg):
    d = cfg["defender"]
    if not w["melee"]:
        return d["ranged_defence"]
    return (skill if d["parry"] == "mirror" else d["parry"]) + d.get("parry_bonus", 0)


def dose(t, w, loc, cfg, rng):
    """One dose, spent on the first wound. Venom: Endurance DoS vs X, the rest is
    a second wound in the same place. Drug: Endurance vs 1 or out after a delay.
    Returns rounds until the target drops, or None."""
    r = tbe.resolve(tbe.d100(rng), t.endurance, cfg["tbe"])
    if w.get("venom"):
        tbe.apply_wound(t, loc, max(0, w["venom"] - r.sl), rng, cfg["tbe"])
    return w["drug_delay"] if w.get("drug_delay") and not r.success else None


def fight(w, skill, tname, cfg, rng):
    t = target(tname, cfg)
    dfn = defence(w, skill, cfg)
    log, dosed, drops = [], not (w.get("venom") or w.get("drug_delay")), None
    for rnd in range(1, cfg["run"]["max_rounds"] + 1):
        out = tbe.attack(t, w, skill + w["bonus"], dfn, cfg, rng)
        log.append(out)
        if out["wounded"] and not dosed:
            dosed = True
            delay = dose(t, w, out["wound_loc"], cfg, rng)
            drops = rnd + delay if delay else None
        if tbe.incapacitated(t, cfg["incapacitation"]) or (drops and rnd >= drops):
            return rnd, log, t.dead
    return None, log, False


def sweep(cfg):
    rng = random.Random(cfg["run"]["seed"])
    R = cfg["run"]
    rows = []
    for extra in R["cs_extra"]:
        for wn in R["weapons"]:
            w = weapon(wn, cfg, extra)
            for skill in R["skills"]:
                for tn in R["targets"]:
                    res = [fight(w, skill, tn, cfg, rng) for _ in range(R["trials"])]
                    row = run.summarise(res, R["trials"], R["incap_by_round"],
                                        {"cs_extra": extra, "weapon": wn, "target": tn, "skill": skill,
                                         "cs_cost": tbe.circumvent_cost(target(tn, cfg), w, cfg["keys"])})
                    hits = sum(r["hit"] for _, log, _ in res for r in log)
                    row["shield_blocked"] = (sum(r.get("shield_blocked", False) for _, log, _ in res for r in log)
                                             / hits if hits else 0.0)
                    row["circumvent_rate"] = (sum(r.get("circumvented", False) for _, log, _ in res for r in log)
                                              / hits if hits else 0.0)
                    rows.append(row)
    base = {(r["cs_extra"], r["weapon"], r["skill"]): r["mean_rounds"]
            for r in rows if r["target"] == R["baseline_target"]}
    for r in rows:
        b = base.get((r["cs_extra"], r["weapon"], r["skill"]))
        r["shield_slowdown"] = (r["mean_rounds"] / b) if (b and r["mean_rounds"]) else None
    return rows


def fmt(col, v):
    if col == "shield_slowdown":
        return "-" if v is None else f"{v:.2f}x"
    return run.fmt(col, v)


COLS = ["weapon", "target", "skill", "cs_cost", "hit_rate", "wound_per_hit", "shield_blocked",
        "circumvent_rate", "incap_by_r{by}", "incap_ever", "mean_rounds", "shield_slowdown"]


def report(rows, cfg, path):
    R = cfg["run"]
    cols = [c.format(by=R["incap_by_round"]) for c in COLS]
    L = [f"# Dune on TBE: shields and Circumvent Shield ({R['trials']} fights per cell, max {R['max_rounds']} rounds)",
         "",
         "TBE only, no reference engine. Defender parries at the attacker's skill (melee) or Dodges at "
         f"{cfg['defender']['ranged_defence']}% (ranged). Rates are per hit unless named per attack. "
         f"`shield_slowdown` = mean rounds vs the same weapon and skill against `{R['baseline_target']}`. "
         "`incap_ever` under 100% means fights hit the round cap.",
         ""]
    for extra in R["cs_extra"]:
        sub = [r for r in rows if r["cs_extra"] == extra]
        L += [f"## Circumvent Shield cost: weapon CS + {extra} (Holtzman: + {cfg['keys']['holtzman_cs_surcharge']} more)", "",
              "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for r in sub:
            L.append("| " + " | ".join(fmt(c, r.get(c)) for c in cols) + " |")
        L.append("")
    sur = cfg["keys"]["holtzman_cs_surcharge"]
    L += [f"## Holtzman full shield, slowdown (Circumvent Shield = weapon CS + {sur} surcharge + sweep)", "",
          "| weapon | skill | " + " | ".join(f"CS+{e + sur}" for e in R["cs_extra"]) + " |",
          "|---|---|" + "---|" * len(R["cs_extra"])]
    for wn in R["weapons"]:
        for skill in R["skills"]:
            cells = []
            for e in R["cs_extra"]:
                r = next(x for x in rows if x["cs_extra"] == e and x["weapon"] == wn
                         and x["skill"] == skill and x["target"] == "holtzman_full")
                cells.append("never" if not r["incap_ever"] else
                             f"{fmt('shield_slowdown', r['shield_slowdown'])} ({r['incap_ever']:.0%})")
            L.append(f"| {wn} | {skill} | " + " | ".join(cells) + " |")
    Path(path).write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-c", "--config", default=str(Path(__file__).parent / "dune.toml"))
    ap.add_argument("--trials", type=int)
    ap.add_argument("--set", action="append", default=[], metavar="SECTION.KEY=VALUE")
    ap.add_argument("--out")
    args = ap.parse_args()
    cfg = run.load(args.config)
    if args.trials:
        cfg["run"]["trials"] = args.trials
    for item in args.set:
        run.apply_override(cfg, item)
    out = Path(args.out or cfg["run"]["out_dir"])
    out.mkdir(parents=True, exist_ok=True)
    rows = sweep(cfg)
    with open(out / "results.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    report(rows, cfg, out / "report.md")
    print(f"wrote {out / 'report.md'}")


if __name__ == "__main__":
    main()
