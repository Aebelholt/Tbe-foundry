"""One shielded duel, played a step at a time. The player decides between every two steps.

    duel_table.py new --file F --name Ilse --melee 70 --dodge 70 --endurance 20 --resolve 20 --foe Corvin --foe-skill 65 --ferocity 4
    duel_table.py init                  roll initiative. Then: first --spend N, or just go on
    duel_table.py attack --favor N      your attack. Lists the maneuvers you may pick
    duel_table.py land cs               pick them: cs (slow blade), cl:Head, unb, com, disarm, trip, none
    duel_table.py taunt SKILL           Wit or Intimidate instead of an attack
    duel_table.py foe                   their attack is rolled and shown before you defend
    duel_table.py defend --with dodge --favor N
    duel_table.py shock --spend | --fall      when a wound would drop you
    duel_table.py yield | show

Every step saves to --file (default duel.json). Your dice are shown and go to rolls.log beside it.
Their skill, wounds and morale go to sealed.log, and the screen describes them in words.
Rules: TBE ch.10-11 and handoff/DUNE_GEAR_DRAFT.md. Keys: sim/dune.toml and sim/duel.toml.
"""
import argparse
import copy
import json
import random
import sys
import tomllib
from dataclasses import asdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sim"))
import dune  # noqa: E402
import tbe  # noqa: E402

RNG = random.SystemRandom()
MOVES = ("cs", "unb", "com", "disarm", "trip")


class Stop(Exception):
    """A step that isn't allowed now."""


@lru_cache
def _files():
    with open(ROOT / "sim/dune.toml", "rb") as f:
        cfg = tomllib.load(f)
    with open(ROOT / "sim/duel.toml", "rb") as f:
        return cfg, tomllib.load(f)


def config():
    return copy.deepcopy(_files())


def roll(skill, ex, cfg, rng):
    r = tbe.resolve(tbe.d100(rng), skill, cfg["tbe"])
    if r.success and ex:
        bonus = cfg["tbe"]["crit_bonus_sl"] if r.crit else 0
        r.sl = max(r.sl - bonus, ex) + bonus
    return r


def shown(r):
    word = "critical failure" if r.crit_fail else "failure" if not r.success else "critical, " if r.crit else ""
    return f"{r.roll % 100:02d}: {word}" + (f"{r.sl} SL" if r.success else "")


class Duel:
    def __init__(self, s, rng=RNG):
        self.s, self.rng, self.open, self.sealed = s, rng, [], []
        self.cfg, self.duel = config()
        self.cfg["keys"]["holtzman_cs_surcharge"] = 1
        self.w = dune.weapon(s["weapon"], self.cfg, 0)
        self.f = {}
        for who in ("you", "foe"):
            t = tbe.Target(**{**s[who]["t"], "holtzman": tuple(s[who]["t"]["holtzman"])})
            self.f[who] = t

    @classmethod
    def new(cls, a, rng=RNG):
        cfg, _ = config()
        t = lambda dt, tough, end, die: asdict(tbe.Target(
            toughness=tough, death_threshold=dt, endurance=end, worn_ap={}, wound_die=die,
            holtzman=tuple(tbe.LOCATIONS)))
        s = {"weapon": a.weapon, "round": 0, "phase": "init", "turns": [], "roll": None, "over": "",
             "you": {"name": a.name, "melee": a.melee, "dodge": a.dodge, "ex": a.ex, "dodge_ex": a.dodge_ex, "init": a.init,
                     "resolve": a.resolve, "penalty": 0, "armed": True, "big": False,
                     "t": t(a.dt, a.toughness, a.endurance, 20)},
             "foe": {"name": a.foe, "melee": a.foe_skill, "init": a.foe_init, "ferocity": a.ferocity,
                     "will": a.foe_will, "penalty": 0, "armed": True, "big": False, "half": False,
                     "t": t(a.foe_dt, 0, a.foe_endurance, 0)}}
        s["you"]["t"]["wp"]["Body"], s["you"]["t"]["total_wp"] = a.wounds, a.wounds
        return cls(s, rng)

    def need(self, *phases):
        if self.s["over"]:
            raise Stop("the duel is over: " + self.s["over"])
        if self.s["phase"] not in phases:
            raise Stop(f"not now. Next step: {self.s['phase']}")

    def spend(self, n, cap=3):
        if not 0 <= n <= cap or n > self.s["you"]["resolve"]:
            raise Stop(f"you can't spend {n} Resolve")
        self.s["you"]["resolve"] -= n
        return 10 * n

    def take_penalty(self, who):
        p, self.s[who]["penalty"] = self.s[who]["penalty"], 0
        return p

    def look(self):
        t, dt = self.f["foe"].total_wp, self.f["foe"].death_threshold
        return "unhurt" if not t else "cut" if t < dt / 4 else "badly hurt" if t < dt / 2 else "barely standing"

    # ---------------------------------------------------------------- turns
    def init(self):
        self.need("init")
        you, foe, self.s["round"] = self.s["you"], self.s["foe"], self.s["round"] + 1
        face = self.rng.randint(1, 10)
        you["now"] = face + you["init"]
        self.open.append(f"Round {self.s['round']}. Initiative d10 {face} + {you['init']} = {you['now']}. "
                         + self.order())

    def order(self):
        you, foe = self.s["you"], self.s["foe"]
        gap = foe["init"] - you["now"]
        self.s["turns"] = ["foe", "attack"] if gap > 0 else ["attack", "foe"]
        self.s["phase"] = self.s["turns"][0]
        self.s["fresh"] = True
        return f"{foe['name']} is faster by {gap}." if gap > 0 else "You go first."

    def first(self, n):
        if not self.s.get("fresh"):
            raise Stop("only straight after initiative")
        self.spend(n, cap=99)
        self.s["you"]["now"] += n
        self.open.append(f"{n} Resolve on speed. " + self.order())

    def done(self):
        """One turn used up. On to the next, or a new round."""
        self.s["turns"] = self.s["turns"][1:]
        self.s["phase"] = self.s["turns"][0] if self.s["turns"] else "init"

    def attack(self, favor=0):
        self.need("attack")
        self.s["fresh"] = False
        you, foe, me, them = self.s["you"], self.s["foe"], self.f["you"], self.f["foe"]
        if me.prone:
            me.prone = False
            self.open.append("You get up. That's your turn.")
            return self.done()
        if not you["armed"]:
            you["armed"] = True
            self.open.append("You pick up your blade. That's your turn.")
            return self.done()
        edge = self.duel["keys"]["prone_bonus"] if them.prone else 0
        a = roll(you["melee"] + edge + self.spend(favor) - self.take_penalty("you"), you["ex"], self.cfg, self.rng)
        self.open.append(f"Your attack, {shown(a)}.")
        d = roll(foe["melee"] - self.take_penalty("foe"), 0, self.cfg, self.rng) if a.success else None
        won, dos = tbe.opposed_attack(a, d)
        if d:
            self.sealed.append(f"foe defends {shown(d)} vs {d.skill}")
            dos += won and d.crit_fail
        if not won:
            self.open.append(f"{foe['name']} {'turns it aside' if a.success else 'has an easy moment'}.")
            return self.done()
        loc = tbe.general_location(a.roll % 10)
        cost = {"cs": tbe.circumvent_cost(them, self.w, self.cfg["keys"]), "unb": 1, "com": 3,
                "cl": self.w["cl_cost"], "disarm": 5, "trip": 6}      # kindjal and crysknife, TBE p.132
        may = [m for m in cost if a.sl >= cost[m]]
        if dos < 3 or not (foe["big"] or them.prone or them.arm_useless or them.stunned or not foe["armed"]):
            may = [m for m in may if m != "com"]
        self.s["roll"] = {"loc": loc, "sl": a.sl, "dos": dos, "may": may, "n": 2 if a.crit else 1}
        self.s["phase"] = "land"
        self.open.append(f"You're through, at the {loc}. {dos} DoS. Pick {self.s['roll']['n']} of: {', '.join(may) or 'none'}.")

    def land(self, picks):
        self.need("land")
        r, foe, them = self.s["roll"], self.s["foe"], self.f["foe"]
        picks = [p for p in picks if p != "none"]
        loc, names = r["loc"], [p.split(":")[0] for p in picks]
        if len(picks) > r["n"] or len(set(names)) < len(names) or any(n not in r["may"] for n in names):
            raise Stop(f"pick up to {r['n']} of: {', '.join(r['may'])}")
        for p in picks:
            if p.startswith("cl"):
                loc = p.partition(":")[2]
                if loc not in tbe.LOCATIONS:
                    raise Stop("cl needs a place: " + ", ".join(f"cl:{x}" for x in tbe.LOCATIONS))
        if "disarm" in names and "Arm" not in loc or "trip" in names and "Leg" not in loc:
            raise Stop("disarm needs an arm, trip needs a leg")
        self.s["roll"] = None
        self.done()
        if "com" in names:
            w = roll(foe["will"] - 10 * (min(r["dos"], 9) // 3), 0, self.cfg, self.rng)
            self.sealed.append(f"foe Willpower {shown(w)} vs {w.skill}")
            if not w.success:
                self.s["over"] = f"{foe['name']} yields"
            self.open.append(f"{foe['name']} {'shakes their head' if w.success else 'yields'}.")
            return
        if "unb" in names:
            foe["penalty"] = self.duel["keys"]["unbalance_penalty"]
            self.open.append(f"{foe['name']} is off balance.")
        if "disarm" in names:
            foe["armed"] = False
            self.open.append("Their blade is on the floor.")
        if "trip" in names:
            them.prone = True
            self.open.append(f"{foe['name']} goes down.")
        wp = tbe.hit_wp(them, loc, self.w, r["dos"], False, "cs" in names, self.cfg["keys"], self.cfg["tbe"])
        if not wp:
            self.open.append("The shield takes the blade.")
            return
        hurt = tbe.apply_wound(them, loc, wp, self.rng, self.cfg["tbe"])
        foe["big"] |= wp >= 3
        self.sealed.append(f"foe takes {wp} WP {loc}, total {them.total_wp}, impaired {hurt}")
        self.open.append(f"The slow blade gets in, {loc}: {wp} WP. {foe['name']} is {self.look()}{', and that part is failing them' if hurt else ''}.")
        if them.dead or them.shock or them.unconscious:
            self.s["over"] = f"{foe['name']} is {'dead' if them.dead else 'down'}"
            self.open.append(self.s["over"] + ".")
            return
        half = them.total_wp >= them.death_threshold / 2 and not foe["half"]
        foe["half"] |= half
        if hurt or half:
            face = self.rng.randint(1, 6)
            self.sealed.append(f"foe Ferocity d6 {face} vs {foe['ferocity']}")
            if face > foe["ferocity"]:
                self.s["over"] = f"{foe['name']} yields"
                self.open.append(self.s["over"] + ".")

    def taunt(self, skill, favor=0, ex=0):
        self.need("attack")
        self.s["fresh"] = False
        a = roll(skill + self.spend(favor) - self.take_penalty("you"), ex, self.cfg, self.rng)
        d = roll(self.s["foe"]["will"] - self.take_penalty("foe"), 0, self.cfg, self.rng)
        won, dos = tbe.opposed_attack(a, d)
        self.sealed.append(f"foe Willpower {shown(d)} vs {d.skill}")
        if won:
            self.s["foe"]["penalty"] = 10 + 10 * (dos // 3)
        self.open.append(f"Your taunt, {shown(a)}. " + ("It lands." if won else "Nothing."))
        self.done()

    def foe(self):
        self.need("foe")
        self.s["fresh"] = False
        foe, them, me = self.s["foe"], self.f["foe"], self.f["you"]
        if them.prone or not foe["armed"]:
            what = "gets up" if them.prone else "snatches the blade back up"
            them.prone, foe["armed"] = False, foe["armed"] if them.prone else True
            self.open.append(f"{foe['name']} {what}.")
            return self.done()
        edge = self.duel["keys"]["prone_bonus"] if me.prone else 0
        a = roll(foe["melee"] + edge - self.take_penalty("foe"), 0, self.cfg, self.rng)
        self.sealed.append(f"foe attacks {shown(a)} vs {a.skill}")
        if not a.success:
            self.open.append(f"{foe['name']} attacks and misses.")
            return self.done()
        self.s["roll"] = asdict(a)
        self.s["phase"] = "defend"
        slow = a.sl >= tbe.circumvent_cost(me, self.w, self.cfg["keys"])
        self.open.append(f"{foe['name']} attacks, {shown(a)}, at your {tbe.general_location(a.roll % 10)}. "
                         + ("The blade is slowing." if slow else "Too fast for the shield, but it will put you off balance."))

    def defend(self, how="dodge", favor=0):
        self.need("defend")
        you, me, foe = self.s["you"], self.f["you"], self.s["foe"]
        if how == "parry" and not you["armed"]:
            raise Stop("you have nothing to parry with")
        skill, ex = (you["dodge"], you["dodge_ex"]) if how == "dodge" else (you["melee"], you["ex"])
        d = roll(skill + self.spend(favor) - self.take_penalty("you"), ex, self.cfg, self.rng)
        a = tbe.Roll(**self.s["roll"])
        self.s["roll"] = None
        won, dos = tbe.opposed_attack(a, d)
        self.open.append(f"Your {how}, {shown(d)}.")
        self.done()
        if not won:
            self.open.append("It doesn't touch you.")
            return
        dos += d.crit_fail
        loc, _, cs = tbe.choose_maneuvers(tbe.general_location(a.roll % 10), a, dos, me, self.w, self.cfg)
        wp = tbe.hit_wp(me, loc, self.w, dos, False, cs, self.cfg["keys"], self.cfg["tbe"])
        if not wp:
            you["penalty"] = self.duel["keys"]["unbalance_penalty"]
            self.open.append("Your shield stops it. You're off balance: -20 to your next roll.")
            return
        before = (me.prone, me.unconscious)
        hurt = tbe.apply_wound(me, loc, wp, self.rng, self.cfg["tbe"])
        self.open.append(f"It gets in, {loc}: {wp} WP, {me.total_wp} of {me.death_threshold} in all"
                         + (". Impaired." if hurt else "."))
        if me.dead or me.shock:
            self.s["before"], self.s["after"] = list(before), self.s["phase"]
            self.s["phase"] = "shock"
            self.open.append(("That kills you" if me.dead else "You're going down")
                             + (f", unless you spend 3 Resolve{' to be Dying instead' if me.dead else ''}. You have {you['resolve']}."
                                if you["resolve"] >= 3 else "."))

    def shock(self, spend):
        self.need("shock")
        me, foe = self.f["you"], self.s["foe"]
        if spend:
            if self.s["you"]["resolve"] < 3:
                raise Stop("you need 3 Resolve")
            self.spend(3)
        if spend and not me.dead:
            me.shock, (me.prone, me.unconscious) = False, self.s["before"]
            self.s["phase"] = self.s["after"]
            self.open.append("You stay up.")
            return
        state = "Dying" if (me.dead and spend) or (not me.dead and me.dying) else "dead" if me.dead else "in Shock"
        me.dead = me.dead and not spend
        self.s["over"] = f"{foe['name']} wins. You're {state}"
        self.open.append(self.s["over"] + ".")

    def give_up(self):
        if self.s["over"]:
            raise Stop("the duel is over")
        self.s["over"] = f"you yield to {self.s['foe']['name']}"
        self.open.append("You yield.")

    def show(self):
        y, m = self.s["you"], self.f["you"]
        self.open.append(f"Round {self.s['round']}, next: {self.s['over'] or self.s['phase']}. You: {m.total_wp} of {m.death_threshold} WP, "
                         f"Resolve {y['resolve']}{', off balance' if y['penalty'] else ''}{', on the floor' if m.prone else ''}. "
                         f"{self.s['foe']['name']}: {self.look()}{', off balance' if self.s['foe']['penalty'] else ''}.")

    def state(self):
        for who in ("you", "foe"):
            self.s[who]["t"] = asdict(self.f[who])
        return self.s


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["new", "init", "first", "attack", "land", "taunt", "foe", "defend", "shock", "yield", "show"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--file", type=Path, default=Path("duel.json"))
    ap.add_argument("--favor", type=int, default=0)
    ap.add_argument("--with", dest="how", choices=["dodge", "parry"], default="dodge")
    ap.add_argument("--spend", nargs="?", type=int, const=3, default=0)
    ap.add_argument("--fall", action="store_true")
    for name, default in (("name", "You"), ("foe", "Foe"), ("weapon", "kindjal")):
        ap.add_argument(f"--{name}", default=default)
    for name, default in (("melee", 50), ("dodge", 50), ("ex", 0), ("dodge-ex", 0), ("endurance", 30), ("resolve", 10), ("dt", 20),
                          ("toughness", 0), ("init", 10), ("wounds", 0), ("foe-skill", 50), ("ferocity", 3), ("foe-dt", 20),
                          ("foe-endurance", 30), ("foe-will", 35), ("foe-init", 15)):
        ap.add_argument(f"--{name}", type=int, default=default)
    a = ap.parse_args(argv)
    try:
        if a.step == "new":
            if a.file.exists():
                raise Stop(f"{a.file} is already there. Use another --file")
            d = Duel.new(a)
        else:
            d = Duel(json.loads(a.file.read_text()))
        if a.step == "shock" and bool(a.spend) == a.fall:
            raise Stop("say --spend or --fall")
        {"new": d.show, "init": d.init, "first": lambda: d.first(a.spend), "attack": lambda: d.attack(a.favor),
         "land": lambda: d.land(a.args), "taunt": lambda: d.taunt(int(a.args[0]), a.favor, a.ex), "foe": d.foe,
         "defend": lambda: d.defend(a.how, a.favor), "shock": lambda: d.shock(bool(a.spend)),
         "yield": d.give_up, "show": d.show}[a.step]()
    except (Stop, FileNotFoundError, IndexError) as e:
        ap.error(str(e) or "taunt needs a skill value")
    a.file.write_text(json.dumps(d.state(), indent=1))
    for name, lines in (("rolls.log", d.open), ("sealed.log", d.sealed)):
        if lines:
            with open(a.file.parent / name, "a") as f:
                f.write("".join(f"duel: {x}\n" for x in lines))
    print("\n".join(d.open))


if __name__ == "__main__":
    main()
