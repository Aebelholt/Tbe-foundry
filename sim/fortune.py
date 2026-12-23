"""Does a House survive its own luck? Monthly fortune rolls on generated Houses.

    python3 sim/fortune.py        # writes sim/out/fortune/report.md

Values live under [fortune] in sim/house.toml.
"""
import argparse
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import house  # noqa: E402
import tbe  # noqa: E402
from intrigue import D100  # noqa: E402


def month(res, steward, F, rng, face=None):
    """One fortune roll. Changes res. Returns (kind, resource)."""
    mod = F["law_low"][1] if res["Law"] <= F["law_low"][0] else F["law_high"][1] if res["Law"] >= F["law_high"][0] else 0
    r = tbe.resolve(face or tbe.d100(rng), steward + mod, D100)
    what = rng.choice(list(res))
    if r.crit_fail:
        kind, change = "disaster", -rng.randint(1, 6)
    elif not r.success:
        kind, change = "trouble", -rng.randint(1, 3)
    elif r.crit:
        kind, change = "windfall", rng.randint(1, 6)
    elif r.sl >= F["good_sl"]:
        kind, change = "boon", rng.randint(1, 3)
    else:
        kind, change = "growth", 1
    res[what] = max(0, res[what] + change)
    return kind, what


def campaign(res, steward, months, F, rng, handled, lean_every=0):
    """handled = chance you fix each trouble yourself before the next roll."""
    res, bad = dict(res), 0
    for m in range(1, months + 1):
        if lean_every and m % lean_every == 0:
            top = max(res, key=res.get)
            res[top] = max(0, res[top] - F["lean"])
        before = dict(res)
        kind, what = month(res, steward, F, rng)
        if kind in ("trouble", "disaster"):
            bad += 1
            if rng.random() < handled:
                res[what] = before[what]           # you fixed it: the House gets it back
            else:
                res[what] = max(0, res[what] - rng.randint(1, F["ignored"]))
    return res, bad


def report(cfg, n, rng):
    F = cfg["fortune"]
    start = sum(sum(house.roll_house("Minor", cfg, rng)["resources"].values()) for _ in range(n)) / n
    L = [f"# House fortunes, House Minor ({n} per row)", "",
         f"Total is the change in all seven resources together. A new House Minor holds {start:.0f} on average.", "",
         "| months | steward | troubles you fix | you lean on it | troubles | total, middle | total, worst tenth | newly at 0 in something |",
         "|---|---|---|---|---|---|---|---|"]
    for months in F["months"]:
        for steward in F["stewards"]:
            for handled, lean in ((1, 0), (.5, 0), (0, 0), (.5, 2)):
                ds, bads, zero = [], 0, 0
                for _ in range(n):
                    a = house.roll_house("Minor", cfg, rng)["resources"]
                    b, bad = campaign(a, steward, months, F, rng, handled, lean)
                    ds.append(sum(b.values()) - sum(a.values()))
                    bads += bad
                    zero += any(b[k] == 0 < a[k] for k in a)
                ds.sort()
                L.append(f"| {months} | {steward} | {handled:.0%} | {'every other month' if lean else 'no'} | {bads / n:.1f} "
                         f"| {ds[n // 2]:+d} | {ds[n // 10]:+d} | {zero / n:.0%} |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=3000)
    text = report(house.load(), ap.parse_args().trials, random.Random(10191))
    out = HERE / "out" / "fortune"
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
