"""Checks for the two-sided duel. Run: python3 -m unittest sim/test_duel.py"""
import random
import sys
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import duel  # noqa: E402
import dune  # noqa: E402
import run  # noqa: E402

CFG = run.load(str(HERE / "dune.toml"))
D = tomllib.loads((HERE / "duel.toml").read_text())


class Rolls:
    """Scripted dice."""
    def __init__(self, *r):
        self.r = list(r)

    def randint(self, a, b):
        return self.r.pop(0)


def pair(ferocity=2):
    t = lambda: dune.target("holtzman_full", CFG)
    return duel.Fighter(50, t()), duel.Fighter(50, t(), ferocity)


def strike(a, d, opt, *rolls):
    return duel.strike(a, d, dune.weapon("kindjal", CFG, 0), 0, D["option"][opt], D, CFG, Rolls(*rolls))


class Duel(unittest.TestCase):
    def test_blocked_hit_unbalances_once(self):
        a, d = pair()
        self.assertEqual(strike(a, d, "book", 21, 90), (None, False))     # 2 SL, shield needs 3
        self.assertTrue(d.off_balance)
        self.assertEqual(d.penalty(D["keys"]), 20)
        self.assertEqual(d.penalty(D["keys"]), 0)
        a, d = pair()
        strike(a, d, "bare", 21, 90)
        self.assertFalse(d.off_balance)

    def test_impairment_costs_turns(self):
        a, _ = pair()
        a.t.stunned = a.t.dropped = True
        self.assertEqual([a.loses_turn() for _ in range(3)], [True, True, False])

    def test_useless_weapon_arm_fights_off_hand(self):
        a, d = pair()
        a.t.weapon_arm_useless = True
        self.assertEqual(strike(a, d, "bare", 41, 90), (None, False))     # 41 misses at 50 - 20

    def test_impaired_npc_tests_ferocity(self):
        # 41: 4 SL, circumvents, 6 WP on the Body. Wound Die 1 impairs, Endurance 10 holds, then D6.
        a, d = pair()
        self.assertEqual(strike(a, d, "book", 41, 90, 1, 10, 3), ("yield", True))
        a, d = pair()
        self.assertEqual(strike(a, d, "book", 41, 90, 1, 10, 2), (None, True))

    def test_compel_needs_disadvantage_and_never_hits_the_player(self):
        a, d = pair()
        d.big_wound = True
        self.assertEqual(strike(a, d, "book", 31, 90, 80), ("yield", False))
        a, d = pair(ferocity=5)
        d.big_wound = True
        self.assertNotEqual(strike(a, d, "book", 31, 90, 10)[0], "yield")
        a, d = pair(ferocity=None)
        d.big_wound = True
        self.assertNotEqual(strike(a, d, "book", 31, 90, 10)[0], "yield")

    def test_pressing_only_when_both_are_under_40(self):
        w = dune.weapon("kindjal", CFG, 0)

        def lives(pc, npc, opt):
            rng, m = random.Random(1), {"pc": pc, "npc": npc, "ferocity": 1}
            return [duel.duel_once(m, D["option"][opt], w, D, CFG, rng) for _ in range(200)]
        self.assertEqual(lives(39, 39, "adopted"), lives(39, 39, "book_press"))
        for pc, npc in ((40, 35), (35, 40), (50, 50)):
            self.assertEqual(lives(pc, npc, "adopted"), lives(pc, npc, "book"))

    def test_yielding_early_saves_your_life(self):
        w, m = dune.weapon("kindjal", CFG, 0), {"pc": 70, "npc": 80, "ferocity": 4}

        def deaths(opt):
            rng = random.Random(1)
            return sum(duel.duel_once(m, D["option"][opt], w, D, CFG, rng)[1:] == ("npc", "dead") for _ in range(1000))
        self.assertLess(deaths("solo_yield"), deaths("solo") / 2)

    def test_even_fight_is_even(self):
        rng, w = random.Random(1), dune.weapon("kindjal", CFG, 0)
        m = {"pc": 50, "npc": 50, "ferocity": 2}
        wins = [duel.duel_once(m, D["option"]["bare"], w, D, CFG, rng)[1] for _ in range(2000)]
        self.assertAlmostEqual(wins.count("pc") / 2000, wins.count("npc") / 2000, delta=0.06)


if __name__ == "__main__":
    unittest.main()
