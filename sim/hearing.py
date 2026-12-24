"""The hearing (intrigue draft, section 3): who wins, and by how much, under a few turn rules.

    python3 sim/hearing.py        # writes sim/out/hearing/report.md

Each side: opening, one turn per witness, own turn, closing. Not modelled: the same-skill rule, leverage, published secrets.
equal: the accuser speaks again until both sides have had the same number of turns.
answer: extra SL when a side cuts instead of building.
liked: how often a side can earn the judge's +2 SL (None = every success by the main speaker).
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import tbe  # noqa: E402

RULES = {"auto_success_max": 5, "auto_fail_min": 99, "crit_bonus_sl": 3}
TRIALS, SEED = 8000, 10191
YOU = {"test character (70 Ex2, +20 a roll)": (90, 2), "a good speaker (60, +10 a roll)": (70, 0)}
THEM = {"Medium 50": 50, "Challenging 65": 65, "Hard 80": 80, "Severe 95": 95}
VARIANTS = {"as played": dict(equal=False, answer=0, liked=None), "equal turns": dict(equal=True, answer=0, liked=None),
            "equal, liked once": dict(equal=True, answer=0, liked=1),
            "equal, liked once, answers +1": dict(equal=True, answer=1, liked=1)}


def hearing(you, them, equal, answer, liked, rng, mine=(50, 65), theirs=(50,)):
    n = {"you": 0, "them": 0}
    left = {s: 99 if liked is None else liked for s in n}
    if liked is None:
        left["them"] = 0                     # as played, the rival never got it

    def turn(side, skill, ex=0, main=False, opening=False):
        other = "them" if side == "you" else "you"
        r = tbe.resolve(tbe.d100(rng), skill, RULES)
        if r.crit_fail:
            n[side] = -(-n[side] // 2)
        if not r.success:
            return
        sl = max(r.sl, ex)
        if main and left[side]:
            sl, left[side] = sl + 2, left[side] - 1
        if not opening and n[other] >= sl + answer and answer:
            n[other] -= sl + answer
        else:
            n[side] += sl

    turn("them", them, main=True, opening=True)
    turn("you", *you, main=True, opening=True)
    for w in theirs:
        turn("them", w)
    for _ in range(1 + len(mine) - len(theirs) if equal else 0):
        turn("them", them, main=True)
    for w in mine:
        turn("you", w)
    turn("you", *you, main=True)
    turn("them", them, main=True)
    turn("you", *you, main=True)
    while n["you"] == n["them"]:
        turn("them", them, main=True)
        turn("you", *you, main=True)
    return n["you"] - n["them"]


def main():
    L = [f"# The hearing ({TRIALS} per cell)", "", "Two witnesses for you (50 and 65), one for them (50). Win, then the share won at a cost / cleanly / with something more.", "",
         "| you | rule | " + " | ".join(THEM) + " |", "|---|---|" + "---|" * len(THEM)]
    for y, you in YOU.items():
        for v, kw in VARIANTS.items():
            row = []
            for t in THEM.values():
                rng = random.Random(SEED)
                x = [hearing(you, t, rng=rng, **kw) for _ in range(TRIALS)]
                p = lambda a, b: sum(a <= i <= b for i in x) / TRIALS
                row.append(f"{p(1, 999):.0%} ({p(1, 5):.0%} / {p(6, 9):.0%} / {p(10, 999):.0%})")
            L.append(f"| {y} | {v} | " + " | ".join(row) + " |")
    out = HERE / "out/hearing"
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
