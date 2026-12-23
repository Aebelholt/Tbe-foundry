"""Intrigue odds on TBE: audience, contest and infiltration for a lone character.

    python3 sim/intrigue.py        # writes sim/out/intrigue/report.md

All values live in sim/intrigue.toml.
"""
import argparse
import random
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import tbe  # noqa: E402

D100 = {"auto_success_max": 5, "auto_fail_min": 99, "crit_bonus_sl": 3}


class Speaker:
    """Two skills, used under TBE's change-of-approach rule: not after a failure, not three times running."""
    def __init__(self, skills, repeat_max):
        self.skills, self.max = skills, repeat_max
        self.last, self.streak, self.failed = None, 0, False

    def roll(self, rng, bonus=0):
        i = 1 if self.last == 0 and (self.failed or self.streak >= self.max) else 0
        r = tbe.resolve(tbe.d100(rng), self.skills[i] + bonus, D100)
        self.streak = self.streak + 1 if i == self.last else 1
        self.last, self.failed = i, not r.success
        return r


def add(total, r):
    return -(-total // 2) if r.crit_fail else total + r.sl


def audience(skills, tolerance, leverage, R, rng, cautious=False):
    """Static encounter on the Timer Die. Bold: walk away at a full success. Cautious: also
    settle for 6+ once the next roll could end it. Returns final SLs."""
    s, total, n, half_tol = Speaker(skills, R["repeat_max"]), 0, 0, -(-(tolerance + R["solo_tolerance"]) // 2)
    while total < R["success"] and not (cautious and total >= 6 and n + 1 > half_tol):
        n += 1
        spend = min(leverage, R["leverage_per_roll"])
        leverage -= spend
        total = add(total, s.roll(rng, 10 * spend))
        if total < R["success"] and rng.randint(1, R["timer_die"]) + half_tol <= n:
            return total // 2 if R["exceed"] == "half" else max(0, total - rng.randint(1, 10))
    return total


def contest(skills, rival, head_start, R, rng):
    """First to the victory condition, all SLs to one's own side. True = you win."""
    a, b = Speaker(skills, R["repeat_max"]), Speaker(rival, R["repeat_max"])
    ta, tb, mine = head_start, 0, rng.random() < .5
    while ta < R["victory"] and tb < R["victory"]:
        if mine:
            ta = add(ta, a.roll(rng))
        else:
            tb = add(tb, b.roll(rng))
        mine = not mine
    return ta >= R["victory"]


def infiltrate(skill, sec, R, rng, strikes=None):
    """Investigation with the Suspicion Die, pressing on when suspected.
    Returns (reached the goal, clues, caught, rolls)."""
    total = n = fails = hits = 0
    strikes = strikes or R["strikes"]
    while total < sec["sl"]:
        n += 1
        r = tbe.resolve(tbe.d100(rng), skill + sec["mod"], D100)
        total = add(total, r)
        fails += not r.success
        if total < sec["sl"] and fails >= sec["fails"] and rng.randint(1, R["timer_die"]) <= n:
            hits += 1
            if hits >= strikes:
                return False, total // 3, True, n
    return True, total // 3, False, n


def report(cfg):
    R, n = cfg["rules"], cfg["run"]["trials"]
    rng = random.Random(cfg["run"]["seed"])
    share = lambda xs: f"{sum(xs) / len(xs):.0%}"
    L = [f"# Intrigue odds, one player character ({n} per cell)", "", "## Audience, Timer Die on", "",
         "Bold holds out for 11 SL. Cautious takes 6+ as soon as the next roll could end it.", "",
         "| you | stance | leverage | bold: fail | cost | success | cautious: fail | cost | success |", "|---|---|---|---|---|---|---|---|---|"]
    for who, sk in cfg["players"].items():
        for st, tol in cfg["audience"].items():
            for lev in (0, 3):
                cells = []
                for cautious in (False, True):
                    x = [audience(sk, tol, lev, R, rng, cautious) for _ in range(n)]
                    cells += [share([v < 6 for v in x]), share([6 <= v < 11 for v in x]), share([v >= 11 for v in x])]
                L.append(f"| {who} {sk[0]}/{sk[1]} | {st} | {lev} | " + " | ".join(cells) + " |")
    L += ["", "## Contest: chance to win", "", "| you | rival 50/35 | rival 65/50 | rival 80/65 | 65/50, 4 SL head start |", "|---|---|---|---|---|"]
    for who, sk in cfg["players"].items():
        L.append(f"| {who} | " + " | ".join(share([contest(sk, rv, h, R, rng) for _ in range(n)])
                 for rv, h in (([50, 35], 0), ([65, 50], 0), ([80, 65], 0), ([65, 50], 4))) + " |")
    L += ["", "## Infiltration", "", "TBE's Suspicion Die catches you on the first hit. Ours warns you first. Pressing on regardless of the warning.", "",
          "| you | security | goal, first hit catches | goal, second hit catches | mean rolls | clues if caught |", "|---|---|---|---|---|---|"]
    for who, sk in cfg["players"].items():
        for name, sec in cfg["infiltration"].items():
            one = [infiltrate(sk[0], sec, R, rng, 1)[0] for _ in range(n)]
            x = [infiltrate(sk[0], sec, R, rng, 2) for _ in range(n)]
            blown = [c for _, c, b, _ in x if b]
            L.append(f"| {who} {sk[0]} | {name} ({sec['sl']} SL) | {share(one)} | {share([g for g, *_ in x])} "
                     f"| {sum(r for *_, r in x) / n:.1f} | {sum(blown) / max(1, len(blown)):.1f} |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int)
    a = ap.parse_args()
    with open(HERE / "intrigue.toml", "rb") as f:
        cfg = tomllib.load(f)
    if a.trials:
        cfg["run"]["trials"] = a.trials
    out = HERE.parent / cfg["run"]["out_dir"]
    out.mkdir(parents=True, exist_ok=True)
    text = report(cfg)
    (out / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
