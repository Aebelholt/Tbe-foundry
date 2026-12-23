"""Dune life path on TBE: check that every path spends the same budget.

Rolls one-career characters through the term loop and spends their points down
the career's focus list. Life Events, Expertise and Savvy are left out, so real
characters land slightly higher. Every value lives in sim/chargen.toml.

    python3 sim/chargen.py                          # writes sim/out/chargen/report.md
    python3 sim/chargen.py --one Smuggler --seed 7  # roll one life, term by term
"""
import argparse
import random
import tomllib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
CATS = ["Combat", "Adventuring", "Social", "Lore"]


def load(path=HERE / "chargen.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)


def band(age, terms, cfg):
    a = cfg["age"]
    young = age <= a["young_max"] and terms <= a["young_max_terms"]
    return "young" if young else "old" if age >= a["old_min"] else "adult"


def ordered(cat, career, cfg):
    """Skills of one category (None = all), career focus first."""
    pool = [s for c in CATS if cat in (None, c) for s in cfg["skills"][c]]
    focus = [s for s in career["focus"] if s in pool]
    return focus + [s for s in pool if s not in focus]


def spend(skills, points, order, cap):
    """Fill skills in order up to the cap. Returns the points used."""
    if points < 0:
        raise ValueError(f"negative budget: {points}")
    left = points
    for s in order:
        add = min(left, cap - skills[s])
        skills[s] += add
        left -= add
    return points - left


def promotion(roll, skill):
    """TBE roll: 01-05 succeeds, 99-00 fails, doubles are special either way."""
    ok = roll <= 5 or (roll <= skill and roll < 99)
    return ok, roll % 11 == 0 or roll == 100 or (ok and roll == skill)


def base(career, cfg):
    sk = {s: 20 for c in CATS for s in cfg["skills"][c]}
    cap = cfg["keys"]["skill_cap"]
    for c in CATS:
        sk[ordered(c, career, cfg)[0]] = 30
    for a in career["ability"]:
        for s in cfg["ability"][a]:
            sk[s] += 5
    bg = cfg["background"][career["background"]]
    for amount, names in ((20, bg["plus20"]), (10, bg["plus10"])):
        for s in names:
            sk[s] = min(cap, sk[s] + amount)
    used = set()
    for amount, n, cat in bg["picks"]:
        for s in [x for x in ordered(cat, career, cfg) if x not in used][:n]:
            sk[s] = min(cap, sk[s] + amount)
            used.add(s)
    return sk


def term_points(sk, career, cfg):
    """Spend one term. Returns (points used, a skill raised this term)."""
    k = cfg["keys"]
    before = dict(sk)
    used = spend(sk, k["term_lead"], ordered(career["lead"], career, cfg), k["skill_cap"])
    used += spend(sk, k["term_second"], ordered(career["second"], career, cfg), k["skill_cap"])
    rest = [s for s in ordered(None, career, cfg)
            if not any(s in cfg["skills"][c] for c in (career["lead"], career["second"]))]
    used += spend(sk, k["term_rest"], rest, k["skill_cap"])
    return used, max((s for s in sk if sk[s] > before[s]), key=lambda s: sk[s])


def life(name, cfg, rng, log=None):
    k, career = cfg["keys"], cfg["career"][name]
    sk = base(career, cfg)
    age, terms, points, promos, patrons, rivals = k["start_age"], 0, 0, 0, 0, 0
    while True:
        terms += 1
        used, tested = term_points(sk, career, cfg)
        points += used
        roll = rng.randint(1, 100)
        ok, doubles = promotion(roll, sk[tested])
        promos += ok
        patrons += ok and doubles
        rivals += (not ok) and doubles
        age += rng.randint(1, k["term_years_die"])
        crisis = rng.randint(1, k["crisis_die"])
        if log is not None:
            log.append(f"Term {terms}: age {age}. {tested} {sk[tested]}, rolled {roll:02d}: "
                       f"{'promoted' if ok else 'passed over'}"
                       f"{(', patron' if ok else ', rival') if doubles else ''}. Crisis die {crisis}.")
        if crisis < terms or terms >= k["max_terms"]:
            break
    b = band(age, terms, cfg)
    adj = cfg["age"][b]
    for _ in range(k["career_terms"] - terms):       # years not lived: same split, no roll
        points += term_points(sk, career, cfg)[0]
    paid = max(0, terms - k["career_terms"]) * (k["term_lead"] + k["term_second"] + k["term_rest"])
    points += spend(sk, k["free_points"] - paid + adj["free"], ordered(None, career, cfg), k["skill_cap"])
    points += spend(sk, adj["lore"], ordered("Lore", career, cfg), k["skill_cap"])
    sk["Endurance"] = max(0, min(k["skill_cap"], sk["Endurance"] + adj["endurance"]))
    talents = min(promos, k["talent_promotions"])
    return {"terms": terms, "age": age, "band": b, "points": points, "promos": promos, "talents": talents,
            "status": promos - talents, "patrons": patrons, "rivals": rivals, "skills": sk}


def crisis_odds(cfg):
    """Exact chance that a life ends after each number of terms."""
    k, alive, out = cfg["keys"], 1.0, {}
    for t in range(1, k["max_terms"] + 1):
        p = 1.0 if t == k["max_terms"] else min(1.0, max(0, t - 1) / k["crisis_die"])
        out[t] = alive * p
        alive *= 1 - p
    return out


def report(cfg, trials, rng):
    k = cfg["keys"]
    L = [f"# Life path check ({trials} lives per career)", "",
         "One career for the whole life, points spent down a focus list. Life Events, Expertise and Savvy are not counted.",
         "", "## Length of life", "", "| terms | chance |", "|---|---|"]
    L += [f"| {t} | {p:.0%} |" for t, p in crisis_odds(cfg).items() if p]
    res = {n: [life(n, cfg, rng) for _ in range(trials)] for n in cfg["career"]}
    every = [r for rs in res.values() for r in rs]
    m = lambda rs, key: sum(r[key] for r in rs) / len(rs)
    pts = {b: sorted({r["points"] for r in every if r["band"] == b}) for b in ("young", "adult", "old")}
    L += ["", f"Mean {m(every, 'terms'):.1f} terms, starting age {m(every, 'age'):.0f} "
          f"({min(r['age'] for r in every)}-{max(r['age'] for r in every)}).",
          "", "## Points spent (life path + Rounding Out)", "",
          "| band | lives | points |", "|---|---|---|"]
    L += [f"| {b} | {sum(r['band'] == b for r in every) / len(every):.0%} | {', '.join(map(str, p))} |" for b, p in pts.items()]
    t = Counter(r["talents"] for r in every)
    L += ["", "## Promotions", "", "Talents earned: " + ", ".join(f"{i}: {t[i] / len(every):.0%}" for i in sorted(t))
          + f". Mean extra Status {m(every, 'status'):.2f}, patrons {m(every, 'patrons'):.2f}, rivals {m(every, 'rivals'):.2f}.",
          "", "## End skills by career (mean)", "",
          f"| career | skills at {k['skill_cap']} | skills at 50+ | best Melee | Dodge | best Social |", "|---|---|---|---|---|---|"]
    for n, rs in res.items():
        f = lambda g: sum(g(r["skills"]) for r in rs) / len(rs)
        L.append(f"| {n} | {f(lambda s: sum(v >= k['skill_cap'] for v in s.values())):.1f} "
                 f"| {f(lambda s: sum(v >= 50 for v in s.values())):.1f} "
                 f"| {f(lambda s: max(v for x, v in s.items() if x.startswith('Melee'))):.0f} | {f(lambda s: s['Dodge']):.0f} "
                 f"| {f(lambda s: max(s[x] for x in cfg['skills']['Social'])):.0f} |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int)
    ap.add_argument("--seed", type=int)
    ap.add_argument("--one", metavar="CAREER")
    a = ap.parse_args()
    cfg = load()
    rng = random.Random(a.seed if a.seed is not None else cfg["run"]["seed"])
    if a.one:
        log = []
        r = life(a.one, cfg, rng, log)
        print("\n".join(log))
        print(f"{r['band'].title()}, {r['age']}. Talents {r['talents']}, extra Status {r['status']}, "
              f"patrons {r['patrons']}, rivals {r['rivals']}.")
        print(", ".join(f"{s} {v}" for s, v in sorted(r["skills"].items(), key=lambda x: -x[1]) if v >= 40))
        return
    out = HERE / "out" / "chargen"
    out.mkdir(parents=True, exist_ok=True)
    text = report(cfg, a.trials or cfg["run"]["trials"], rng)
    (out / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
