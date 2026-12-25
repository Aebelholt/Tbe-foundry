"""Pacing for the Witcher case loop: how far the case gets, and what a night buys.

    python3 sim/witcher_case.py

Tables are in witcher/WITCHER_CASE_LOOP_DRAFT.md. Uses TBE's own skill rolls.
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from tbe import d100, resolve

RULES = {"auto_success_max": 5, "auto_fail_min": 99, "crit_bonus_sl": 3}
N = 40000


def steps_landed(days, die, rng):
    """Roll the die each evening. Equal to or under the days since the last step: it moves."""
    steps = since = 0
    for _ in range(days):
        since += 1
        if rng.randint(1, die) <= since:
            steps, since = steps + 1, 0
    return steps


def scene_clues(skill, rng):
    """Three rolls at one scene, one extra clue per 3 SL in all. The core clue is free."""
    return sum(resolve(d100(rng), skill, RULES).sl for _ in range(3)) // 3


def prep(skill, rng):
    r = resolve(d100(rng), skill, RULES)
    return 1 + r.sl // 2 if r.success else 0


def opening(skill, preps, prep_skill, rng, useful=True):
    favor = sum(prep(prep_skill, rng) for _ in range(preps))
    r = resolve(d100(rng), skill + 10 * min(3, favor) * useful, RULES)
    return ("ground" if r.sl >= 5 else "even") if r.success else "theirs"


def main():
    rng = random.Random(1269)
    print("Steps landed by the hunt: average, and chance of 4 or more")
    for days in (4, 6, 8, 10):
        row = []
        for die in (6, 8, 10):
            s = [steps_landed(days, die, rng) for _ in range(N)]
            row.append(f"D{die} {sum(s)/N:.1f} / {sum(x >= 4 for x in s)/N:.0%}")
        print(f"  {days} days:", "  ".join(row))
    print("Extra clues from one scene, three rolls: average, and chance of none")
    for skill in (40, 60, 80):
        c = [scene_clues(skill, rng) for _ in range(N)]
        print(f"  {skill}: {sum(c)/N:.1f} / {c.count(0)/N:.0%}")
    print("Opening roll at 60, preparing with 60: your terms / even / theirs")
    for preps in (0, 1, 2, 4):
        o = [opening(60, preps, 60, rng) for _ in range(N)]
        print(f"  {preps} rolls:", " / ".join(f"{o.count(k)/N:.0%}" for k in ("ground", "even", "theirs")))


if __name__ == "__main__":
    main()
