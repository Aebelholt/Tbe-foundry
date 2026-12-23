"""Dice for the GM. Prints every roll and logs it. Real dice only: no rerolls, no edits.

    python3 play/roll.py 2d6+3                       plain dice
    python3 play/roll.py d10 --why "Danger Die, Heat 2" --under 2
    python3 play/roll.py check 60 --mod -20 --favor 2 --why "Persuade the factor"
    python3 play/roll.py check 60 --ex 2             Expertise: at least 2 SL on a success
    python3 play/roll.py d10 --under 3 --sealed --why "enemy plan"

check: a TBE skill roll with SL and criticals. --favor adds 10 each, 3 at most.
--under N: says yes if the total is N or less.
--sealed: the result goes only to the sealed log, for the GM to read there.
Logs go in the folder given by --logs (default: where you run it): rolls.log and sealed.log.

Dice notation and output follow the Lazy GM dice roller by mshea (CC0 1.0).
"""
import argparse
import datetime
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim"))
import tbe  # noqa: E402

RNG = random.SystemRandom()
D100 = {"auto_success_max": 5, "auto_fail_min": 99, "crit_bonus_sl": 3}


def dice(text, rng=RNG):
    """'2d6+3' -> (total, '2d6 (4, 1) + 3 = 8')."""
    m = re.fullmatch(r"(\d*)d(\d+)([+-]\d+)?", text.lower().replace(" ", ""))
    if not m or not 1 <= int(m[1] or 1) <= 100 or int(m[2]) < 2:
        raise ValueError(f"not dice: {text!r} (try d10 or 2d6+3)")
    n, sides, mod = int(m[1] or 1), int(m[2]), int(m[3] or 0)
    rolls = [rng.randint(1, sides) for _ in range(n)]
    total = sum(rolls) + mod
    s = f"{n}d{sides}" + (f" ({', '.join(map(str, rolls))})" if n > 1 or mod else "")
    if mod:
        s += f" {'+' if mod > 0 else '-'} {abs(mod)}"
    return total, f"{s} = {total}"


def check(skill, mod=0, favor=0, rng=RNG, ex=0):
    if not 0 <= favor <= 3:
        raise ValueError("Favor is 0 to 3 a roll")
    if ex and not 2 <= ex <= min(4, skill // 20):
        raise ValueError("Expertise is 2 at skill 40, 3 at 60, 4 at 80")
    target = skill + mod + 10 * favor
    face = tbe.d100(rng)
    r = tbe.resolve(face, target, D100)
    if r.success and ex:
        bonus = D100["crit_bonus_sl"] if r.crit else 0
        r.sl = max(r.sl - bonus, ex) + bonus
    word = "CRITICAL FAILURE" if r.crit_fail else "failure" if not r.success else \
        "CRITICAL SUCCESS" if r.crit else "success"
    parts = f"{skill}" + (f" {mod:+d}" if mod else "") + (f" +{10 * favor} Favor" if favor else "") + (f" Ex{ex}" if ex else "")
    return r, f"D100 {face % 100:02d} vs {target} ({parts}): {word}" + (f", {r.sl} SL" if r.success else "")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", help="dice such as 2d6+3, or 'check'")
    ap.add_argument("skill", nargs="?", type=int)
    ap.add_argument("--mod", type=int, default=0)
    ap.add_argument("--favor", type=int, default=0)
    ap.add_argument("--ex", type=int, default=0)
    ap.add_argument("--under", type=int)
    ap.add_argument("--why", default="")
    ap.add_argument("--sealed", action="store_true")
    ap.add_argument("--logs", type=Path, default=Path("."))
    a = ap.parse_args(argv)
    try:
        if a.what == "check":
            if a.skill is None:
                ap.error("check needs a skill value")
            line = check(a.skill, a.mod, a.favor, ex=a.ex)[1]
        else:
            if a.skill is not None or a.mod or a.favor or a.ex:
                ap.error("for plain dice, write the modifier in the dice: d10+2")
            total, line = dice(a.what)
            if a.under is not None:
                line += f", {a.under} or less: {'YES' if total <= a.under else 'no'}"
    except ValueError as e:
        ap.error(str(e))
    line = f"{a.why}: {line}" if a.why else line
    a.logs.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(a.logs / ("sealed.log" if a.sealed else "rolls.log"), "a") as f:
        f.write(f"{stamp}  {line}\n")
    print("Sealed roll made." if a.sealed else line)


if __name__ == "__main__":
    main()
