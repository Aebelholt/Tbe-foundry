"""Crossing dangerous ground alone, and the Fatigue of a journey leg.

    python3 sim/travel.py        # writes sim/out/travel/report.md

All values live in sim/travel.toml.
"""
import argparse
import random
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import tbe  # noqa: E402
from intrigue import D100, add  # noqa: E402


def share(xs):
    return f"{sum(xs) / len(xs):.0%}"


def cross(skill, need, heat, R, rng, lures=0, cover=False):
    """Extended roll under the Danger Die, pressing on after a sign.
    A lure is spent on the first sign: sign gone, Heat back to its start. Cover does the
    same on every sign, but costs progress.
    Returns (signs seen, it arrived, rolls)."""
    total = n = hits = signs = 0
    start = heat
    while total < need:
        n += 1
        r = tbe.resolve(tbe.d100(rng), skill, D100)
        total = add(total, r)
        heat += not r.success
        if total < need and rng.randint(1, R["danger_die"]) <= heat:
            hits += 1
            signs += 1
            if hits >= R["strikes"]:
                return signs, True, n
            if lures:
                lures, hits, heat = lures - 1, 0, start
            elif cover:
                total, hits, heat = max(0, total - R["cover_cost"]), 0, start
    return signs, False, n


def escape(skill, R, rng):
    """'clean', 'cost' or 'caught'."""
    total = 0
    for _ in range(R["escape_rolls"]):
        total = add(total, tbe.resolve(tbe.d100(rng), skill, D100))
        if total >= R["escape_clean"]:
            return "clean"
    return "cost" if total >= R["escape_cost"] else "caught"


def leg_fatigue(skill, ground, J, rng):
    """Journey steps 3-4 for a lone traveller: Guide and Quartermaster on the same skill."""
    guide, quarter = (tbe.resolve(tbe.d100(rng), skill, D100) for _ in range(2))
    mod = ground + J["solo"] + quarter.sl
    mod -= 3 * quarter.crit_fail + (3 if guide.crit_fail else 0 if guide.success else 1)
    roll = rng.randint(1, 10) + mod
    if 14 <= roll <= 17:
        return 1                       # "one PC takes 1", and alone that is you
    return next((f for top, f in J["fatigue"] if roll <= top), 0)


def report(cfg, n):
    R, J, rng = cfg["rules"], cfg["journey"], random.Random(cfg["run"]["seed"])
    L = [f"# Travel odds, one player character ({n} per cell)", "", "## Dangerous ground", "",
         "Pressing on after the sign, except in the lure and cover columns. 'Caught' and 'pays' count the escape that follows an arrival.", "",
         "| you | distance | Heat | no sign | it arrives | pays to get away | caught | caught, one lure | rolls | rolls if you take cover |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for who, (skill, run) in cfg["players"].items():
        for dist, need in cfg["distance"].items():
            for name, heat in cfg["heat"].items():
                x = [cross(skill, need, heat, R, rng) for _ in range(n)]
                out = [escape(run, R, rng) if a else "" for _, a, _ in x]
                lure = [cross(skill, need, heat, R, rng, 1)[1] and escape(run, R, rng) == "caught" for _ in range(n)]
                L.append(f"| {who} {skill}/{run} | {dist} | {name} | {share([s == 0 for s, _, _ in x])} "
                         f"| {share([a for _, a, _ in x])} | {share([o == 'cost' for o in out])} "
                         f"| {share([o == 'caught' for o in out])} | {share(lure)} | {sum(k for *_, k in x) / n:.1f} "
                         f"| {sum(cross(skill, need, heat, R, rng, 0, True)[2] for _ in range(n)) / n:.1f} |")
    L += ["", "## Fatigue per journey leg, travelling alone", "", "| Track and Survival | " + " | ".join(J["ground"]) + " |",
          "|---|" + "---|" * len(J["ground"])]
    for skill in (40, 60, 70):
        L.append(f"| {skill} | " + " | ".join(
            f"{sum(leg_fatigue(skill, g, J, rng) for _ in range(n)) / n:.1f}" for g in J["ground"].values()) + " |")
    return "\n".join(L) + "\n"


def main():
    cfg = tomllib.loads((HERE / "travel.toml").read_text())
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=cfg["run"]["trials"])
    text = report(cfg, ap.parse_args().trials)
    out = HERE.parent / cfg["run"]["out_dir"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
