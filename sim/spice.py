"""Spice: how fast the habit takes hold, and how long you last without. Rules in handoff/DUNE_SPICE_DRAFT.md.

    python3 sim/spice.py
"""
import random

THRESHOLD = 20          # Death Threshold of a middling human (TBE p.174): over it kills
STEP = 2                # a week without costs STEP x weeks, less your SLs


def hooked_after(n, start=0):
    """Chance that D10 rolled equal to or under Hook at least once while Hook climbs n steps."""
    free = 1.0
    for hook in range(start + 1, start + n + 1):
        free *= max(0, 10 - hook) / 10
    return 1 - free


def endurance(skill, rng):
    """SLs on a success, 0 on a failure: tens die, least 1. 01-05 succeeds, 99-00 fails."""
    r = rng.randint(1, 100)
    ok = r <= 5 or (r <= skill and r < 99)
    return max(1, r // 10) if ok else 0


def weeks_to_die(skill, rng, threshold=THRESHOLD, step=STEP):
    total, week = 0, 0
    while total <= threshold:
        week += 1
        total += max(0, step * week - endurance(skill, rng))
    return week


def main(trials=20000, seed=10191):
    print("Hooked after:", " ".join(f"{n}:{hooked_after(n):.0%}" for n in range(1, 8)))
    for skill in (30, 50, 70):
        rng = random.Random(seed)
        w = sorted(weeks_to_die(skill, rng) for _ in range(trials))
        print(f"Endurance {skill}: dead in week {w[trials // 20]}-{w[-trials // 20]}, median {w[trials // 2]}")


if __name__ == "__main__":
    main()
