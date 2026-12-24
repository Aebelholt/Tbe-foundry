"""Dune life path on TBE: check that every path spends the same budget.

Rolls characters who aim for one career through the term loop (enlist or be
drafted, survive, get promoted, age, crisis) and spends their points down that
career's focus list. A mishap forces a change of career. Life Events, Expertise and Savvy are left out, so real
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


def term_points(sk, job, aim, cfg):
    """Spend one term: the job sets the categories, the aim sets the order. Returns (points used, a skill raised)."""
    k = cfg["keys"]
    before = dict(sk)
    used = spend(sk, k["term_lead"], ordered(job["lead"], aim, cfg), k["skill_cap"])
    used += spend(sk, k["term_second"], ordered(job["second"], aim, cfg), k["skill_cap"])
    rest = [s for s in ordered(None, aim, cfg)
            if not any(s in cfg["skills"][c] for c in (job["lead"], job["second"]))]
    used += spend(sk, k["term_rest"], rest, k["skill_cap"])
    return used, max((s for s in sk if sk[s] > before[s]), key=lambda s: sk[s])


def enlist(want, sk, cfg, rng):
    """Try for a career. Returns (career you get, drafted?)."""
    skill = cfg["career"][want]["enlist"]
    if not skill or promotion(rng.randint(1, 100), sk[skill] + cfg["keys"]["enlist_mod"])[0]:
        return want, False
    return rng.choice(cfg["draft"]["table"]), True


def muster(jobs, promos, cfg, rng):
    """One benefit roll per term survived, plus some for promotions. Coin is capped, the rest is goods."""
    k, m = cfg["keys"], cfg["muster"]
    if not jobs:
        return 0, []
    rolls = len(jobs) + (k["muster_high"] if promos >= 3 else k["muster_low"] if promos else 0)
    bonus = 1 if promos >= 3 else 0
    n_coin = min(k["max_coin_rolls"], rolls // 2)
    coin = sum(m["coin"][rng.randint(0, 5) + bonus] for _ in range(n_coin))
    goods = [m[cfg["career"][rng.choice(jobs)]["muster"]][rng.randint(0, 5) + bonus] for _ in range(rolls - n_coin)]
    return coin, goods


def life(name, cfg, rng, log=None):
    k, aim = cfg["keys"], cfg["career"][name]
    sk = base(aim, cfg)
    age, terms, points, promos, patrons, rivals = k["start_age"], 0, 0, 0, 0, 0
    say = log.append if log is not None else (lambda _: None)
    want, job, drafted_first, left, served, mishaps = name, None, False, set(), [], []
    while True:
        terms += 1
        if job is None:
            job, drafted = enlist(want, sk, cfg, rng)
            drafted_first |= drafted and terms == 1
            say(f"Term {terms}: " + (f"turned away from {want}, drafted as {job}." if drafted else f"becomes {job}."))
        else:
            say(f"Term {terms}: still {job}.")
        career = cfg["career"][job]
        used, tested = term_points(sk, career, aim, cfg)
        points += used
        safe = max(career["survive"], key=lambda s: sk[s])
        roll = rng.randint(1, 100)
        if promotion(roll, sk[safe] + k["survival_mod"])[0]:
            served.append(job)
            roll = rng.randint(1, 100)
            ok, doubles = promotion(roll, sk[tested])
            promos += ok
            patrons += ok and doubles
            rivals += (not ok) and doubles
            age += rng.randint(1, k["term_years_die"])
            say(f"  {tested} {sk[tested]}, rolled {roll:02d}: {'promoted' if ok else 'passed over'}"
                f"{(', gains a patron' if ok else ', gains a rival') if doubles else ''}.")
        else:
            mishaps.append(rng.choice(cfg["mishap"]["table"]))
            age += rng.randint(1, k["mishap_years_die"])
            say(f"  Mishap ({safe} {sk[safe]} +{k['survival_mod']}, rolled {roll:02d}). {mishaps[-1]}. Leaves {job}.")
            left.add(job)
            open_jobs = [n for n, c in cfg["career"].items() if n not in left and not c.get("school")]
            want, job = (name if name in open_jobs else rng.choice(open_jobs)), None
        crisis = rng.randint(1, k["crisis_die"])
        say(f"  Age {age}. Crisis die {crisis}{': it hits' if crisis < terms or terms >= k['max_terms'] else ''}.")
        if crisis < terms or terms >= k["max_terms"]:
            break
    b = band(age, terms, cfg)
    adj = cfg["age"][b]
    for _ in range(k["career_terms"] - terms):       # years not lived: same split, no roll
        points += term_points(sk, aim, aim, cfg)[0]
    paid = max(0, terms - k["career_terms"]) * (k["term_lead"] + k["term_second"] + k["term_rest"])
    points += spend(sk, k["free_points"] - paid + adj["free"], ordered(None, aim, cfg), k["skill_cap"])
    points += spend(sk, adj["lore"], ordered("Lore", aim, cfg), k["skill_cap"])
    sk["Endurance"] = max(0, min(k["skill_cap"], sk["Endurance"] + adj["endurance"]))
    talents = min(promos, k["talent_promotions"])
    coin, goods = muster(served, promos, cfg, rng)
    status = promos - talents + goods.count("+1 Status") - sum("-1 Status" in x for x in mishaps)
    return {"terms": terms, "age": age, "band": b, "points": points, "promos": promos, "talents": talents,
            "status": status, "patrons": patrons, "rivals": rivals, "skills": sk, "drafted": drafted_first,
            "mishaps": mishaps, "coin": coin, "goods": goods}


def tidy(goods):
    """Mustered-out secrets get a grade: one is a Fact, two or more trade up to Proof."""
    n = goods.count("Someone's secret")
    rest = [g for g in goods if g not in ("Someone's secret", "+1 Status")]
    return rest + (["someone's secret, Proof (5)" if n > 1 else "someone's secret, Fact (3)"] if n else [])


def sheet(r, name, cfg):
    """The finished sheet: what is set, every skill, and what is still yours to choose."""
    dt = 20 + cfg["age"][r["band"]]["dt"]
    L = [f"{r['band'].title()}, {r['age']}. Status {max(0, r['status']):d}, patrons {r['patrons']}, rivals {r['rivals']}.",
         f"Musters out with {r['coin']} coin; {'; '.join(tidy(r['goods'])) or 'no goods'}.", "",
         f"Max Resolve 10, Initiative +10, Toughness 0, Death Threshold {dt}, Lethality Level {-(-dt // 3)}."]
    for c in CATS:
        L.append(f"{c}: " + ", ".join(f"{s} {r['skills'][s]}" for s in sorted(cfg["skills"][c], key=lambda s: -r["skills"][s])))
    lead, gap = cfg["career"][name]["lead"], cfg["keys"]["talent_promotions"] - r["talents"]
    L += ["", "Yours to choose:",
          "- 5 Attribute points. Each buys 2 Resolve (14 at most), 1 Initiative or 2 Death Threshold. Two buy 1 Toughness.",
          f"- Ability Scores: {' and '.join(cfg['career'][name]['ability'])}, the script's pick, +5s already counted. Each also gives one Expertise level, one Talent and a descriptor (TBE p.86).",
          f"- Talents: {r['talents']} from promotion (career lead: {lead})" + (f", {gap} from Adventuring or Miscellaneous." if gap else "."),
          "- Free for solo play: Enhanced Defense Solo, Solo Constitution, Lone Wanderer.",
          "- Expertise: one level for being Human, plus what background, Life Events and age give. Ex2 needs skill 40, Ex3 60, Ex4 80.",
          "- Two or three Personality Traits (TBE p.110), and three goals: against the crisis, from a Life Event, and one apart from the enemy.",
          "- Rounding Out: one Talent and three Savvy skills. Being Human: one more of each.",
          "- Life Events, by the book."]
    return "\n".join(L)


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
         "Each life aims for one career, and points follow that career's focus list. Entry gates, Life Events, Expertise and Savvy are not counted.",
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
          + f". Mean Status gained {m(every, 'status'):.2f}, patrons {m(every, 'patrons'):.2f}, rivals {m(every, 'rivals'):.2f}.",
          "", "## Enlistment, survival, mustering out", "",
          f"- Drafted at 18: {m(every, 'drafted'):.0%}. Among careers that roll to get in: "
          f"{m([r for n, rs in res.items() if cfg['career'][n]['enlist'] for r in rs], 'drafted'):.0%}.",
          f"- Lives with a mishap: {sum(bool(r['mishaps']) for r in every) / len(every):.0%}. "
          f"Mean mishaps {sum(len(r['mishaps']) for r in every) / len(every):.2f}.",
          f"- Mean coin {m(every, 'coin'):.0f}, mean goods {sum(len(r['goods']) for r in every) / len(every):.1f}. "
          f"Lives that muster out with nothing: {sum(not r['goods'] and not r['coin'] for r in every) / len(every):.1%}.",
          "", "## End skills by first-choice career (mean)", "",
          f"| career | mishaps | skills at {k['skill_cap']} | skills at 50+ | best Melee | Dodge | best Social |", "|---|---|---|---|---|---|---|"]
    for n, rs in res.items():
        f = lambda g: sum(g(r["skills"]) for r in rs) / len(rs)
        L.append(f"| {n} | {sum(len(r['mishaps']) for r in rs) / len(rs):.2f} | {f(lambda s: sum(v >= k['skill_cap'] for v in s.values())):.1f} "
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
        print("\n" + sheet(r, a.one, cfg))
        return
    out = HERE / "out" / "chargen"
    out.mkdir(parents=True, exist_ok=True)
    text = report(cfg, a.trials or cfg["run"]["trials"], rng)
    (out / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
