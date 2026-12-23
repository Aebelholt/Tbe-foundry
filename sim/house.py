"""Roll a Dune House: type, domains, seven resources, history, enemies, crisis.

The last historical event is the crisis that ends every life path and starts
the campaign. Every value lives in sim/house.toml. Names, places and years are
left to the designer.

    python3 sim/house.py --type Minor --seed 3
    python3 sim/house.py --check             # writes sim/out/house/report.md
"""
import argparse
import random
import tomllib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent


def load(path=HERE / "house.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)


def d6(n, rng):
    return sum(rng.randint(1, 6) for _ in range(n))


def banded(bands, roll):
    return next(name for top, name in bands if roll <= top)


def deltas(event, names, rng):
    """Resource changes for one event."""
    if event["name"] == "Infrastructure":
        return {n: d6(1, rng) for n in rng.sample(names, 2)}
    if event["name"] == "Madness":
        return {n: 6 - d6(2, rng) for n in names}
    return {n: (1 if m > 0 else -1) * d6(abs(m), rng) for n, m in zip(names, event["mods"]) if m}


def roll_house(kind, cfg, rng):
    k, names, t = cfg["keys"], cfg["resources"]["names"], cfg["type"][kind]
    res = {n: max(1, d6(k["resource_dice"], rng) + t["mod"]) for n in names}
    slots = names * k["extra_max_per_resource"]
    for n in rng.sample(slots, k["extra_d6"]):
        res[n] += d6(1, rng)
    dom = rng.sample([(a, w) for a in cfg["domains"]["areas"] for w in cfg["domains"]["kinds"]],
                     t["primary"] + t["secondary"])
    era = cfg["founding"][-1 if kind == "Nascent" else rng.randint(0, 5)]
    history = []
    for _ in range(max(1, d6(1, rng) + era["bonus"])):
        event = cfg["event"][d6(3, rng) - 3]
        change = deltas(event, names, rng)
        for n, v in change.items():
            res[n] = max(0, res[n] + v)
        history.append((event, change))
    enemies = [(who, banded(cfg["hatred"]["bands"], rng.randint(1, 20)), banded(cfg["reason"]["bands"], rng.randint(1, 20)))
               for who in t["enemies"]]
    return {"type": kind, "era": era["name"], "primary": dom[:t["primary"]], "secondary": dom[t["primary"]:],
            "resources": res, "history": history, "enemies": enemies, "crisis": history[-1][0]}


def show(h):
    dom = lambda ds: ", ".join(f"{a} ({w.lower()})" for a, w in ds) or "none"
    L = [f"Type: {h['type']}. Founded: {h['era']}.",
         f"Primary domain: {dom(h['primary'])}. Secondary: {dom(h['secondary'])}.", "", "History:"]
    for i, (e, ch) in enumerate(h["history"], 1):
        tag = " (origin, and the crisis)" if len(h["history"]) == 1 else " (origin)" if i == 1 else " (the crisis)" if i == len(h["history"]) else ""
        L.append(f"  {i}. {e['name']}{tag}: " + ", ".join(f"{n} {v:+d}" for n, v in ch.items()))
    L += ["", "Resources: " + ", ".join(f"{n} {v}" for n, v in h["resources"].items()),
          "Enemies: " + ("; ".join(f"{w}, {x.lower()}, over {r.lower()}" for w, x, r in h["enemies"]) or "none yet, the crisis makes the first"),
          "", f"Crisis: {h['crisis']['name']}. {h['crisis']['crisis']}"]
    if h["crisis"]["good"]:
        L.append("The House gained by it. The crisis is whoever wants to take that away.")
    return "\n".join(L)


def check(cfg, trials, rng):
    names = cfg["resources"]["names"]
    L = [f"# House check ({trials} per type)", "",
         "| type | mean resource | lowest-highest | mean events | House at 0 in something |", "|---|---|---|---|---|"]
    ends = Counter()
    for kind in cfg["type"]:
        hs = [roll_house(kind, cfg, rng) for _ in range(trials)]
        ends.update(h["crisis"]["name"] for h in hs)
        v = [x for h in hs for x in h["resources"].values()]
        L.append(f"| {kind} | {sum(v) / len(v):.0f} | {min(v)}-{max(v)} | {sum(len(h['history']) for h in hs) / trials:.1f} "
                 f"| {sum(min(h['resources'].values()) == 0 for h in hs) / trials:.0%} |")
    total, good = sum(ends.values()), {e["name"]: e["good"] for e in cfg["event"]}
    L += ["", f"Crisis falls on a gain in {sum(c for n, c in ends.items() if good[n]) / total:.0%} of Houses.", "",
          "| crisis | chance |", "|---|---|"] + [f"| {e['name']} | {ends[e['name']] / total:.0%} |" for e in cfg["event"]]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", default="Minor", choices=["Nascent", "Minor", "Major", "Great"])
    ap.add_argument("--seed", type=int)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    cfg = load()
    if a.check:
        out = HERE / "out" / "house"
        out.mkdir(parents=True, exist_ok=True)
        text = check(cfg, 5000, random.Random(10191))
        (out / "report.md").write_text(text)
        print(text)
        return
    seed = a.seed if a.seed is not None else random.randrange(10**6)
    print(f"Seed {seed}\n" + show(roll_house(a.type, cfg, random.Random(seed))))


if __name__ == "__main__":
    main()
