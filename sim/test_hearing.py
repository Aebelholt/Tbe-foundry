"""Run: python3 -m unittest sim/test_hearing.py"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import hearing  # noqa: E402


class Hearing(unittest.TestCase):
    def test_equal_turns_make_an_even_match(self):
        rng = random.Random(1)
        n = 4000
        w = sum(hearing.hearing((65, 0), 65, True, 0, 1, rng, mine=(50,), theirs=(50,)) > 0 for _ in range(n)) / n
        self.assertAlmostEqual(w, .5, delta=.03)

    def test_never_a_tie(self):
        rng = random.Random(2)
        self.assertTrue(all(hearing.hearing((50, 0), 50, True, 1, 1, rng) for _ in range(500)))


if __name__ == "__main__":
    unittest.main()
