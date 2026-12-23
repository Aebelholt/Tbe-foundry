"""Checks for the intrigue odds. Run: python3 -m unittest sim/test_intrigue.py"""
import random
import sys
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import intrigue  # noqa: E402

CFG = tomllib.loads((HERE / "intrigue.toml").read_text())
R = CFG["rules"]


class Rolls:
    def __init__(self, *r):
        self.r = list(r)

    def randint(self, a, b):
        return self.r.pop(0)

    def random(self):
        return 0.0


class Intrigue(unittest.TestCase):
    def test_change_of_approach(self):
        s = intrigue.Speaker([60, 50], 2)
        used = []
        for roll in (10, 10, 10, 90, 10, 90, 10):
            s.roll(Rolls(roll))
            used.append(s.last)
        self.assertEqual(used, [0, 0, 1, 0, 1, 0, 1])      # third in a row barred, and never right after a failure

    def test_critical_failure_halves(self):
        s = intrigue.Speaker([60, 50], 2)
        self.assertEqual(intrigue.add(7, s.roll(Rolls(88))), 4)

    def test_audience_cut_short_halves(self):
        # Wary 4 + solo 2, halved: 3. Roll 60 crits for 9, then three failures; die 1 + 3 ends it on roll 4.
        rolls = Rolls(60, 10, 91, 10, 91, 10, 91, 1)
        self.assertEqual(intrigue.audience([60, 60], 4, 0, R, rolls), 4)

    def test_cautious_banks(self):
        self.assertEqual(intrigue.audience([60, 60], 4, 0, R, Rolls(60, 10, 91, 10, 91, 10), True), 9)

    def test_warning_before_capture(self):
        sec = CFG["infiltration"]["Tight"]
        self.assertTrue(intrigue.infiltrate(60, sec, R, Rolls(90, 1), 1)[2])
        self.assertEqual(intrigue.infiltrate(60, sec, R, Rolls(90, 1, 90, 1), 2), (False, 0, True, 2))

    def test_better_position_never_hurts(self):
        rng, n = random.Random(1), 3000
        win = lambda tol, lev: sum(intrigue.audience([60, 50], tol, lev, R, rng) >= 11 for _ in range(n)) / n
        self.assertGreater(win(7, 0), win(2, 0))
        self.assertGreater(win(4, 3), win(4, 0))


if __name__ == "__main__":
    unittest.main()
