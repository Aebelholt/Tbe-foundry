"""Checks for the House roller. Run: python3 -m unittest sim/test_house.py"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import house  # noqa: E402

CFG = house.load()


class House(unittest.TestCase):
    def rolled(self, kind, n=300):
        rng = random.Random(1)
        return [house.roll_house(kind, CFG, rng) for _ in range(n)]

    def test_tables_cover_the_dice(self):
        self.assertEqual(len(CFG["event"]), 16)          # 3D6: 3-18
        self.assertEqual(len(CFG["founding"]), 6)
        for t in ("hatred", "reason"):
            self.assertEqual(CFG[t]["bands"][-1][0], 20)
        for e in CFG["event"]:
            self.assertIn(len(e["mods"]), (0, 7), e["name"])
            self.assertTrue(e["crisis"])

    def test_shape(self):
        for kind, t in CFG["type"].items():
            for h in self.rolled(kind):
                self.assertGreaterEqual(len(h["history"]), 1)
                self.assertGreaterEqual(min(h["resources"].values()), 0)
                self.assertEqual(len(h["enemies"]), len(t["enemies"]))
                self.assertEqual((len(h["primary"]), len(h["secondary"])), (t["primary"], t["secondary"]))
                self.assertIs(h["crisis"], h["history"][-1][0])

    def test_nascent_house_is_new(self):
        self.assertTrue(all(h["era"].startswith("New") for h in self.rolled("Nascent")))

    def test_same_seed_same_house(self):
        a, b = (house.show(house.roll_house("Minor", CFG, random.Random(5))) for _ in range(2))
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
