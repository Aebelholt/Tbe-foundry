"""Checks for the travel odds. Run: python3 -m unittest sim/test_travel.py"""
import random
import sys
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import travel  # noqa: E402

CFG = tomllib.loads((HERE / "travel.toml").read_text())
R, J = CFG["rules"], CFG["journey"]


class Rolls:
    def __init__(self, *r):
        self.r = list(r)

    def randint(self, a, b):
        return self.r.pop(0)


class Travel(unittest.TestCase):
    def test_sign_then_arrival(self):
        self.assertEqual(travel.cross(60, 12, 2, R, Rolls(10, 2, 10, 2)), (2, True, 2))

    def test_failure_raises_heat(self):
        # Heat 1. A failure makes it 2, so a 2 is now a sign; the roll after it is safe on a 3.
        self.assertEqual(travel.cross(60, 9, 1, R, Rolls(90, 2, 58, 3, 58)), (1, False, 3))

    def test_lure_clears_the_sign(self):
        self.assertEqual(travel.cross(60, 9, 2, R, Rolls(10, 2, 58, 2, 58), 1), (2, False, 3))

    def test_cover_costs_progress(self):
        self.assertEqual(travel.cross(60, 9, 2, R, Rolls(58, 2, 58, 9, 58), 0, True), (1, False, 3))

    def test_escape_bands(self):
        self.assertEqual(travel.escape(60, R, Rolls(58, 58)), "clean")
        self.assertEqual(travel.escape(60, R, Rolls(30, 91, 91)), "cost")
        self.assertEqual(travel.escape(60, R, Rolls(91, 91, 91)), "caught")

    def test_harsher_ground_tires_more(self):
        rng = random.Random(1)
        mean = lambda g: sum(travel.leg_fatigue(60, g, J, rng) for _ in range(4000)) / 4000
        self.assertGreater(mean(-5), mean(-3))
        self.assertGreater(mean(-3), mean(2))


if __name__ == "__main__":
    unittest.main()
