"""Checks for the GM dice. Run: python3 -m unittest play/test_roll.py"""
import contextlib
import io
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import roll  # noqa: E402


class Rolls:
    def __init__(self, *r):
        self.r = list(r)

    def randint(self, a, b):
        return self.r.pop(0)


class Dice(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(roll.dice("2d6+3", Rolls(4, 1)), (8, "2d6 (4, 1) + 3 = 8"))
        self.assertEqual(roll.dice("d10-1", Rolls(7)), (6, "1d10 (7) - 1 = 6"))
        for bad in ("d1", "0d6", "banana"):
            with self.assertRaises(ValueError):
                roll.dice(bad)

    def test_expertise(self):
        self.assertEqual(roll.check(65, rng=Rolls(16), ex=2)[0].sl, 2)      # TBE's own example
        self.assertEqual(roll.check(65, rng=Rolls(48), ex=2)[0].sl, 4)
        self.assertEqual(roll.check(65, rng=Rolls(90), ex=2)[0].sl, 0)
        with self.assertRaises(ValueError):
            roll.check(55, ex=3)

    def test_check(self):
        self.assertEqual(roll.check(60, -20, 2, Rolls(52))[1], "D100 52 vs 60 (60 -20 +20 Favor): success, 5 SL")
        self.assertIn("CRITICAL SUCCESS, 7 SL", roll.check(60, 0, 0, Rolls(44))[1])
        self.assertIn("D100 00 vs 60 (60): CRITICAL FAILURE", roll.check(60, 0, 0, Rolls(100))[1])
        with self.assertRaises(ValueError):
            roll.check(60, 0, 4)

    def test_sealed_stays_sealed(self):
        with tempfile.TemporaryDirectory() as d:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                roll.main(["d10", "--under", "3", "--sealed", "--why", "enemy plan", "--logs", d])
            self.assertEqual(out.getvalue(), "Sealed roll made.\n")
            self.assertIn("enemy plan: 1d10", (Path(d) / "sealed.log").read_text())
            self.assertFalse((Path(d) / "rolls.log").exists())

    def test_fair(self):
        c = Counter(roll.dice("d10")[0] for _ in range(20000))
        self.assertEqual(set(c), set(range(1, 11)))
        self.assertTrue(all(1700 < v < 2300 for v in c.values()))


if __name__ == "__main__":
    unittest.main()
