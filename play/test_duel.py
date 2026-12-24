"""Checks for the step-by-step duel. Run: python3 -m unittest play/test_duel.py"""
import argparse
import json
import random
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import duel_table as duel  # noqa: E402

BASE = dict(name="A", foe="B", weapon="kindjal", melee=70, dodge=70, ex=0, dodge_ex=0, endurance=30, resolve=20, dt=20, toughness=0,
            init=10, wounds=0, foe_skill=65, ferocity=3, foe_dt=20, foe_toughness=0, foe_endurance=30, foe_will=35, foe_init=15)


class Dice:
    def __init__(self, *r):
        self.r = list(r)

    def randint(self, a, b):
        return self.r.pop(0)


def start(*dice, **kw):
    return duel.Duel.new(argparse.Namespace(**{**BASE, **kw}), Dice(*dice))


def play(seed):
    """Auto-player with the sim's habits: slow blade when it can, one 3-Resolve save."""
    d = start(**{})
    d.rng, saved = random.Random(seed), False
    while not d.s["over"] and d.s["round"] < 60:
        p = d.s["phase"]
        if p == "land":
            may = d.s["roll"]["may"]
            d.land(["com"] if "com" in may else ["cs"] if "cs" in may else ["unb"])
        elif p == "shock":
            d.shock(not saved)
            saved = True
        else:
            getattr(d, p)()
        d = duel.Duel(json.loads(json.dumps(d.state())), d.rng)      # every step survives a save
    return d.s["over"]


class Steps(unittest.TestCase):
    def test_slow_blade_wounds_and_fast_one_does_not(self):
        d = start(9, 50, 80, 10)
        d.init(), d.attack(), d.land(["cs"])
        self.assertEqual(d.f["foe"].total_wp, 7)
        d = start(9, 50, 80)
        d.init(), d.attack(), d.land(["none"])
        self.assertEqual(d.f["foe"].total_wp, 0)

    def test_foe_numbers_stay_sealed(self):
        d = start(9, 50, 60)
        d.init(), d.attack()
        self.assertNotIn("65", " ".join(d.open))
        self.assertIn("vs 65", " ".join(d.sealed))

    def test_resolve_buys_speed_and_favor(self):
        d = start(1, 80, 90)
        d.init()
        self.assertEqual(d.s["phase"], "foe")
        d.first(4)
        self.assertEqual((d.s["phase"], d.s["you"]["resolve"]), ("attack", 16))
        d.attack(3)
        self.assertEqual((d.s["phase"], d.s["you"]["resolve"]), ("land", 13))
        with self.assertRaises(duel.Stop):
            d.spend(4)

    def test_speed_only_right_after_initiative(self):
        d = start(9, 90)
        d.init(), d.attack()
        with self.assertRaises(duel.Stop):
            d.first(3)

    def test_order_of_steps_is_kept(self):
        with self.assertRaises(duel.Stop):
            start().attack()

    def test_shock_is_the_players_choice(self):
        for spend, over in ((True, False), (False, True)):
            d = start(1, 64, 90, 1, 90)      # foe first, 6 SL, defence fails, Wound Die 1, Endurance fails
            d.init(), d.foe(), d.defend()
            self.assertEqual(d.s["phase"], "shock")
            d.shock(spend)
            self.assertEqual(bool(d.s["over"]), over)

    def test_expertise_sets_a_floor(self):
        self.assertEqual(duel.roll(70, 3, duel.config()[0], Dice(12)).sl, 3)
        self.assertEqual(duel.roll(70, 3, duel.config()[0], Dice(11)).sl, 6)
        self.assertEqual(duel.roll(70, 3, duel.config()[0], Dice(90)).sl, 0)

    def test_useless_arm_drops_the_blade_then_fights_off_hand(self):
        d = start(1, 56, 90, 2)           # foe first, 5 SL at the right arm, Wound Die 2: even, so useless
        d.init(), d.foe(), d.defend()
        self.assertTrue(d.f["you"].weapon_arm_useless)
        self.assertFalse(d.s["you"]["armed"])
        d.attack()                        # spends the turn picking it up
        self.assertTrue(d.s["you"]["armed"])
        self.assertEqual(d.off_hand("you"), 20)

    def test_a_stunned_foe_loses_one_action(self):
        d = start(9, 90)
        d.init(), d.attack()
        d.f["foe"].stunned = True
        d.foe()
        self.assertEqual((d.s["phase"], d.f["foe"].stunned), ("init", False))

    def test_named_weapons_and_limits(self):
        for name in ("sword", "pulse-sword", "rapier"):
            start(weapon=name)
        for bad in (dict(weapon="spoon"), dict(ex=9)):
            with self.assertRaises(duel.Stop):
                start(**bad)
        d = start(9, 65, 90, ferocity=6)
        d.f["foe"].prone = True
        d.init(), d.attack()
        self.assertNotIn("com", d.s["roll"]["may"])

    def test_agrees_with_the_sim(self):
        n = 1500
        c = Counter("win" if o.startswith("B") and "wins" not in o else "lose" for o in map(play, range(n)))
        self.assertAlmostEqual(c["win"] / n, .88, delta=.06)      # sim/out/duel: 70 v 65, solo


if __name__ == "__main__":
    unittest.main()
