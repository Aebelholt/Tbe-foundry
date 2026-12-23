"""Checks for House fortunes. Run: python3 -m unittest sim/test_fortune.py"""
import random
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import fortune  # noqa: E402
import house  # noqa: E402

CFG = house.load()
F = CFG["fortune"]
FLAT = {n: 30 for n in CFG["resources"]["names"]}


class Fortune(unittest.TestCase):
    def kind(self, face, **over):
        res = {**FLAT, **over}
        return fortune.month(res, 50, F, random.Random(1), face)[0], sum(res.values()) - sum({**FLAT, **over}.values())

    def test_bands(self):
        self.assertEqual(self.kind(12), ("growth", 1))
        self.assertEqual(self.kind(45)[0], "boon")
        self.assertEqual(self.kind(33)[0], "windfall")
        self.assertEqual(self.kind(76)[0], "trouble")
        self.assertEqual(self.kind(77)[0], "disaster")

    def test_law_matters(self):
        self.assertEqual(self.kind(45, Law=20)[0], "trouble")
        self.assertEqual(self.kind(58, Law=51)[0], "boon")

    def test_never_below_zero(self):
        res = {n: 0 for n in FLAT}
        fortune.month(res, 50, F, random.Random(1), 77)
        self.assertEqual(min(res.values()), 0)

    def test_fixing_restores(self):
        for seed in range(40):
            end, _ = fortune.campaign(FLAT, 50, 1, F, random.Random(seed), 1)
            self.assertGreaterEqual(sum(end.values()), sum(FLAT.values()))

    def test_ignoring_trouble_costs(self):
        rng = random.Random(1)
        mean = lambda h: sum(sum(fortune.campaign(FLAT, 50, 12, F, rng, h)[0].values()) for _ in range(800)) / 800
        self.assertGreater(mean(1), mean(0) + 5)


if __name__ == "__main__":
    unittest.main()
