# Mechanics handoff: TBE in a Dune setting

From the Twilight: 2000 → TBE conversion work in this repo. Read this before you design any Dune mechanics.

## 1. Where things stand

- The T2K project ran The Broken Empires (TBE) as its resolution engine (attack, defense, damage, wounds) and kept 4e for everything else (stats, gear, travel, chargen).
- `sim/` is a Monte Carlo combat simulator. It runs the conversion keys through TBE as written and compares the results with native 4e. The keys are final for firearms: TBE mean rounds to incapacitation come out at a median 1.04× native 4e, with 72 of 75 matchups within 1.5×.
- The Dune pivot keeps TBE as the engine. It has **no reference system yet**, and 4e was the yardstick for every key below. Choose that first (§5, decision 1).

## 2. TBE core, as implemented and tested (keep it unchanged)

Sources: the Foundry bundle `tbe-foundry.bundle`, `data/core_rules.json` (verbatim book quotes with page numbers), plus its attack macro. The page numbers below are TBE core book pages.

- **Roll:** d100 roll-under. SL = the tens die (0 counts as 1). Crit = doubles under skill, or the exact skill value: +3 SL. 01-05 always succeeds and 99-00 always fails. Skill over 100 adds bonus SL. (p.15-18)
- **Opposed:** higher SL wins. Ties go to crit over non-crit, then the higher die, then the higher skill. DoS = winner SL − loser SL. (p.19-20)
- **Hit location:** the attacker's ones die gives the general location (1-5 Body, 6 R Arm, 7 L Arm, 8 R Leg, 9 L Leg, 0 Head). The defender's ones die gives the detail. (p.171)
- **Wound:** Dmg + DoS − AP (worn armor plus **shield AP**). (p.171)
- **Wound Die:** d10 + Toughness. If the result is at or under the location's total WP, the location is Impaired. A natural 10 always avoids it. A second impairment on the same location means Shock. The first Body impairment calls for an Endurance roll or Shock. Head: even means Shock and unconscious, odd means stunned. Arm even: useless. Leg odd: prone. (p.172)
- **Death:** DT 20 at start (p.86). LL = ceil(DT/3) (p.87).
- **Traits and maneuvers:** Piercing bypasses that many worn AP and **never reduces shield AP** (p.132). Pierce Armor costs 4 SL, gives Piercing 3, and needs AP 4 or more (p.163). You get 1 maneuver, or 2 on a crit, gated on rolled SL.
- **Hazards:** a Damaging hazard deals its Strand value in damage (solo docs). The T2K keys used this for Blast, with Dodge DoS reducing it.

> The detail that matters for Dune: TBE already tracks shield AP separately from armor, and Piercing can't touch it. A Holtzman-style shield could start from that hook (see §5).

## 3. What we learned (this transfers)

1. **Hit chance sets the pace, not damage.** With v1 keys, TBE ran 1.5-2× slower than 4e, almost entirely because TBE hit 30/50/70% against 4e's 48/69/79%. A flat +20 to the attack skill fixed it. Dodge mattered little.
2. **Linear DoS makes armor irrelevant.** Under Dmg + DoS − AP, 93-97% of rifle hits got through fresh plate, against 13-58% natively. The fix was the **stepped** rule: where AP > 0, use Dmg + 3·floor(DoS/3) − AP, and unarmored hits stay linear. A hard "gate" rule over-corrected and broke heavy weapons.
3. **Cheap Choose Location turns into headshot spam.** At SL ≥ 3, attackers shot the head every time. Pricing it at the weapon's crit + 2 SL fixed it. Light weapons may need their own price (the M9 got `cl_cost = 6`).
4. **Measure armor with maneuvers off as well.** Choose Location hides how armor really performs, because attackers simply aim around it.
5. **Use mean rounds, not medians.** Integer medians made the divergence flags noisy.
6. **Defender assumptions shift results.** Dodge and Endurance skill, Toughness and DT are all assumptions. Write them down and get the user to confirm them.

## 4. What does NOT transfer (it was calibrated to 4e)

| Key | T2K value | Why it can't carry over as is |
|---|---|---|
| `firearm_bonus` | +20 | Tuned so TBE hit rates match 4e's dice pool |
| `damage_mult`, `armor_mult` | ×3 | Converts 4e's 1-4 damage scale |
| Stepped step | 3 | Mirrors "4e extra success = +1 damage", ×3 |
| Choose Location | crit + 2 | Uses the 4e Crit rating |
| Skill % from letters | A40/B30/C20/D10 | 4e attribute and skill letters |
| Ammo dice, extra hits | 4e RoF | 4e automatic-fire model |

If the Dune source has no stats of its own, write TBE-native values and test them against a pace target instead of a reference engine (§5, decision 1).

## 5. Open decisions for the user (ask, don't assume)

Ask these one at a time and in this order. Each answer changes what the sim has to model.

1. **Reference and stat source.** Will stats come from an existing Dune RPG, the user's own write-ups, or TBE-native values? Is there a reference engine to calibrate against, or only a pace target (for example, "an average duel ends in N rounds")?
2. **Shields.** Should they use TBE's shield AP, a rule where only a slow attack gets through, or something else? Does a shield block ranged attacks fully?
3. **Melee vs ranged.** The sim only covers ranged fire, one attack per round. Dune play is likely melee-heavy, so get TBE's melee and parry rules (they aren't in `core_rules.json`) and their page numbers from the user.
4. **Special interactions.** Are there weapon and shield pairings with outsized consequences, and should those be a mechanic or a ruling at the table?
5. **What ends a fight.** Is it Shock and death, as in T2K, or are duels lethal sooner?
6. **Hazards and poison.** Will environmental threats and toxins go through Damaging hazards, or need a new subsystem?
7. **Armor.** Which armor exists, and with what AP? Does the stepped rule stay?

**Speculative, not agreed:** one option for decision 2 is to model shields as shield AP, with Pierce Armor replaced by a "slow strike" maneuver that bypasses shield AP at an SL cost. That would fit inside TBE's existing maneuver gate. Test it before anyone adopts it.

## 6. Reusing the simulator

- Every key lives in `sim/config.toml`. To check rules, run `python3 -m unittest sim/test_tbe.py` (28 tests). To A/B a key, use `python3 sim/compare.py --vary section.key=a,b`.
- `sim/tbe.py` is setting-agnostic: keep it as the engine.
- `sim/native.py` is the 4e reference. Swap it for the Dune reference, or drop it and set flags against a pace target.
- Work needed for Dune:
  - a melee attack path, with parry or defense per TBE's melee rules
  - shield AP as its own term in `effective_ap` that Piercing can't reduce
  - several attacks or a different action economy, if the source uses one
  - new weapon, armor and target blocks in the config
- Keep the method: one key per change, run the sweep with maneuvers on and off, then read the flags (near-useless, armor irrelevant, diverges from reference).

## 7. Files and constraints

- This repo: `sim/` (engine, sweeps, tests, `out/` results) and `tbe-foundry.bundle` (TBE source rules).
- The other designer's T2K solo kit (`TBE2000_Solo_Kit_v0_1_1.zip`) stays outside the repo. It uses different keys (Aim +20 per shot, Dodge and Endurance 40, DT 35/LL 18). Its adapter layer (`engine/tbe2000.py`) and its play loop, with `ready` checks, saves and recorded rulings, are worth reusing. Never read or commit `sealed.md`.
- User style: be concise and don't use em-dashes. Ask one clarifying question when something is ambiguous. Don't expand scope or pivot without permission, and label anything speculative. Don't invent facts about the setting's canon or the user's campaign.
