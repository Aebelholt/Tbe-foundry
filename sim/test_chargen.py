"""Checks for the Dune life path roller. Run: python3 -m unittest sim/test_chargen.py"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import chargen  # noqa: E402

CFG = chargen.load()
K = CFG["keys"]


class LifePath(unittest.TestCase):
    def lives(self, n=300):
        rng = random.Random(1)
        return [chargen.life(c, CFG, rng) for c in CFG["career"] for _ in range(n)]

    def test_budget_is_fixed_per_age_band(self):
        want = {b: 300 + CFG["age"][b]["free"] + CFG["age"][b]["lore"] for b in ("young", "adult", "old")}
        for r in self.lives():
            self.assertEqual(r["points"], want[r["band"]])

    def test_no_negative_budget(self):
        with self.assertRaises(ValueError):
            chargen.spend({"Dodge": 40}, -30, ["Dodge"], 70)
        self.assertEqual(chargen.band(24, 6, CFG), "adult")   # six short terms: free pool is already 0
        self.assertEqual(chargen.band(24, 3, CFG), "young")

    def test_no_skill_over_cap(self):
        for r in self.lives():
            self.assertLessEqual(max(r["skills"].values()), K["skill_cap"])

    def test_most_combat_points_match_tbe_warrior(self):
        # TBE Warrior: 80 from the career + 100 Rounding Out
        for terms in range(2, K["max_terms"] + 1):
            free = K["free_points"] - max(0, terms - K["career_terms"]) * 50
            self.assertLessEqual(max(terms, K["career_terms"]) * K["term_lead"] + free, 180)

    def test_crisis_odds(self):
        odds = chargen.crisis_odds(CFG)
        self.assertEqual(odds[1], 0)
        self.assertAlmostEqual(odds[2], 1 / 8)
        self.assertAlmostEqual(sum(odds.values()), 1)

    def test_secrets_are_graded(self):
        s = "Someone's secret"
        self.assertEqual(chargen.tidy([s]), ["someone's secret, Fact (3)"])
        self.assertEqual(chargen.tidy([s, "Fine tools", s]), ["Fine tools", "someone's secret, Proof (5)"])

    def test_sheet_is_complete(self):
        r = chargen.life("Agent", CFG, random.Random(3))
        text = chargen.sheet(r, "Agent", CFG)
        for skill in (s for c in CFG["skills"].values() for s in c):
            self.assertIn(f"{skill} {r['skills'][skill]}", text)
        for part in ("Death Threshold", "Expertise", "Personality Traits", "goal", "14 at most", "Charisma and Dexterity"):
            self.assertIn(part, text)

    def test_promotion_roll(self):
        self.assertEqual(chargen.promotion(3, 1), (True, False))
        self.assertEqual(chargen.promotion(33, 50), (True, True))
        self.assertEqual(chargen.promotion(66, 50), (False, True))
        self.assertEqual(chargen.promotion(99, 100), (False, True))
        self.assertEqual(chargen.promotion(100, 100), (False, True))

    def test_every_job_named_in_a_table_exists(self):
        skills = {s for c in CFG["skills"].values() for s in c}
        self.assertEqual(len(CFG["draft"]["table"]), 6)
        self.assertLessEqual(set(CFG["draft"]["table"]), set(CFG["career"]))
        for n, c in CFG["career"].items():
            self.assertLessEqual(set(c["survive"]) | set(c["focus"]) | ({c["enlist"]} - {""}), skills, n)
            self.assertEqual(len(CFG["muster"][c["muster"]]), 7)
        self.assertEqual(len(CFG["muster"]["coin"]), 7)

    def test_school_only_as_first_choice(self):
        rng = random.Random(2)
        for _ in range(300):
            log = []
            chargen.life("Soldier", CFG, rng, log)
            self.assertFalse(any(x in line for line in log for x in ("Mentat", "Bene Gesserit", "Guild Agent")))

    def test_soldier_is_never_turned_away(self):
        rng, sk = random.Random(3), {}
        self.assertTrue(all(chargen.enlist("Soldier", sk, CFG, rng) == ("Soldier", False) for _ in range(50)))

    def test_muster(self):
        rng = random.Random(4)
        self.assertEqual(chargen.muster([], 0, CFG, rng), (0, []))
        coin, goods = chargen.muster(["Soldier"] * 6, 4, CFG, rng)       # 6 terms + 2, three on coin
        self.assertEqual(len(goods), 5)
        self.assertGreaterEqual(coin, 3 * CFG["muster"]["coin"][1])


if __name__ == "__main__":
    unittest.main()
