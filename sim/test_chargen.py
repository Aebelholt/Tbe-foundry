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

    def test_promotion_roll(self):
        self.assertEqual(chargen.promotion(3, 1), (True, False))
        self.assertEqual(chargen.promotion(33, 50), (True, True))
        self.assertEqual(chargen.promotion(66, 50), (False, True))
        self.assertEqual(chargen.promotion(99, 100), (False, True))
        self.assertEqual(chargen.promotion(100, 100), (False, True))


if __name__ == "__main__":
    unittest.main()
