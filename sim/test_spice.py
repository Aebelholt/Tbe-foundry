"""Run: python3 -m unittest sim/test_spice.py"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spice  # noqa: E402


class Spice(unittest.TestCase):
    def test_hook_odds_by_hand(self):
        self.assertAlmostEqual(spice.hooked_after(1), .1)
        self.assertAlmostEqual(spice.hooked_after(3), 1 - .9 * .8 * .7)
        self.assertEqual(spice.hooked_after(10), 1)

    def test_no_skill_dies_when_the_sum_passes_the_threshold(self):
        # 2+4+6+8 = 20 is alive, week five kills. Endurance 0 still succeeds on 01-05.
        weeks = [spice.weeks_to_die(0, random.Random(s)) for s in range(200)]
        self.assertGreaterEqual(min(weeks), 5)
        self.assertEqual(sorted(weeks)[100], 5)

    def test_six_weeks_can_only_just_kill_the_healthy(self):
        # 1+2+3+4+5+6 = 21, one over: a single SL saves you.
        lived = [spice.survives(50, random.Random(s))[0] for s in range(500)]
        self.assertGreater(sum(lived), 480)
        self.assertFalse(spice.survives(0, random.Random(3), wounds=21)[0])


if __name__ == "__main__":
    unittest.main()
