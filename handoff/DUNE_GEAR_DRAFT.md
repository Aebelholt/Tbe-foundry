# Dune gear for TBE: draft v0.2

Each item has three layers:
- **Setting behavior** (Dune: Adventures in the Imperium Core Rulebook): what the item does in the fiction. This wins over the other game books. Frank Herbert's novels win over it.
- **Reference stats** (Only War Core Rulebook): the nearest 40k equivalent's numbers.
- **TBE stats**: provisional. §3 is the play list. §4 shows what the simulator says about it.

**New in v0.2** (all [NEW], my rulings to accept or change): stunner, poison, pulse-sword, crysknife, hazards, prices.

Sources:
- **Dune core (DC):** p.23 (lasguns, shields and the Great Convention), p.167-175 (conflict, defensive assets, dueling, skirmish), p.193-196 (asset listings), Slow Blade talent.
- **Only War core (OW):** Table 6-9 (ranged weapons), Table 6-12 (melee weapons), the armour table, force fields and the Toxic quality.

## 1. Provisional conversion keys (all untested)

| Key | Proposal | Why |
|---|---|---|
| Firearm Dmg | Anchor to the validated T2K rifle: OW basic rifles (1d10+3, Pen 0) = TBE Dmg 6, like the M16A2. Pistols (1d10+2) = Dmg 3-4, near the M9. | Reuses numbers already calibrated against 4e |
| Armor AP | TBE AP = OW AP, 1:1 | OW flak vest (Body 3) matches the T2K flak jacket (AP 3). OW carapace (6) matches T2K plate (AP 6). Both sit inside TBE's own range (leather 3, mail 5, plate 7). |
| Pen → Piercing | TBE Piercing = OW Pen, 1:1 | Both subtract directly from armor |
| Melee Dmg | **Use TBE's own melee table** (Foundry bundle `equipment.json`): dagger 1, shortsword 2, rapier 2, broadsword 4, longsword 4/5 | TBE is a melee-first fantasy engine, so its blades need no conversion |
| DoS vs armor | Keep the stepped rule | Validated in T2K |
| Firearm bonus +20 | **Open.** It was calibrated to 4e hit rates. | Re-test against OW pace |

**TBE already has weapons. The table columns are maneuver SL costs, in the core book's order:** `CL` Choose Location, `CS` Circumvent Shield, `Dis` Disarm, `T` Trip. CL runs 2-5 for melee and 6 for missiles. That matches the 5-6 SL we settled on for T2K firearms, which counts as independent support for Crit + 2.

## 2. Shields (the setting's central rule)

**What Dune says (DC):**
- Ranged attacks can't harm someone behind a personal shield.
- A melee attack gets through only if it is slow enough.
- In skirmish, a shield adds +1 Difficulty to melee attacks.
- The Slow Blade talent lets an attacker who buys extra dice with Momentum ignore one defensive asset.
- A semi-shield (half-shield) covers part of the body, can be moved around, and makes ranged attacks +1 Difficulty, or +2 in skirmish.
- A shield also stops the wearer from making ranged attacks.
- Shielded fighters tend not to wear armor.
- On Arrakis, a shield draws sandworms.

**OW force field, for reference:** roll d100 on each attack. A result at or under the Protection Rating (refractor 30, conversion 50) negates the attack, and low rolls can overload the field. It's chance-based. **Dune's shield is not chance-based**, so OW only gives us numbers for comparison here, not the rule.

**Proposal for TBE (speculative):**

| Rule | TBE mechanic |
|---|---|
| Full shield vs ranged | The attack does no damage, even with Circumvent Shield. No roll is needed. **Built.** |
| Full shield vs melee | **Circumvent Shield, as written in TBE**: a weapon maneuver, gated on rolled SL, costing the weapon's `CS` column **+1 against a Holtzman field** (dagger, shortsword and rapier 3, broadsword 4, longsword 5-6). It is the slow blade. Without it, a melee hit does no damage. Ordinary TBE shields keep the CS cost as written. **Built in the simulator** (§4). |
| Slow Blade talent | TBE's Shield Maneuver: Circumvent Shield costs 1 less SL with one Combat skill. |
| Semi-shield | The wearer declares the covered locations (Body plus one side, per DC). Hits there count as a full shield. Attackers reach the gaps with Choose Location or a lucky roll, which uses TBE's two-die hit location directly. **Built** (simulated as Body, L Arm and L Leg). |
| Shield plus armor | **The slow blade finds the gap.** A hit that circumvents a Holtzman field ignores worn armor. Armor under a shield still costs its penalties, so few bother. **Settled.** Switch: `keys.slow_blade_finds_gap`. |
| Shield on open sand | It calls a worm at once. Travel draft, §6. [*Dune*] |
| Shielded wearer firing | Not allowed |

**When a lasgun beam meets a shield, both explode.** The novels say so, and that the size can't be predicted. They overrule DC p.23, where only one goes. The table is [NEW]:

| D10 | |
|---|---|
| 1-4 | Whoever fired and whoever wore the shield die. Nobody else. |
| 5-8 | Everyone in the building, or within a long shot outdoors |
| 9-10 | A district is gone. From far off, nobody can tell it from an atomic. |

**Afterwards:** the Great Convention bans it as it bans atomics, and the penalty for those is your planet (D 294). If it's traced to your House, you face the Landsraad, and they start the contest with 4 SLs. On a 9-10, your House is finished if you lose. In the deep desert there may be nobody left to trace it.

## 3. Item list

Prices are in coin, on the same scale as TBE silver. Columns are TBE's: CL Choose Location, CS Circumvent Shield, Dis Disarm, T Trip. Against a Holtzman field, CS costs 1 more.

### Melee

| Item | Use TBE's | Dmg | CL / CS / Dis / T | Price | Notes |
|---|---|---|---|---|---|
| Bodkin | Dagger | 1 | 2 / 2 / 5 / 6 | 20 | Easy to hide. Piercing 5 on a prone or grappled foe. |
| Kindjal | Shortsword | 2 | 2 / 2 / 5 / 6 | 60 | The House sidearm |
| Crysknife | Shortsword | 2 | 2 / 2 / 5 / 6 | Never sold | Often carries venom. Showing one to outsiders has consequences. An unfixed one falls apart after a week away from a body (D 36). |
| Rapier | Rapier | 2 | 2 / 2 / 4 / 7 | 100 | Defensive: +10 to parry |
| Sword | Broadsword | 4 | 3 / 3 / 4 / 5 | 100 | |
| Pulse-sword | Broadsword | 4 | 3 / 3 / 4 / 5 | 300 | Piercing 2. On open sand, it calls worms as a shield does. |

- **Crysknife changed.** I had it as a dagger. DC gives it the kindjal's length, so it now has the kindjal's numbers.
- **A fine blade** from mustering out has one TBE masterwork improvement.

### Ranged

All get the +20 firearm bonus (assumption A2). None can be fired from inside a shield.

| Item | Dmg | CL / CS | Ammo | Price | Notes |
|---|---|---|---|---|---|
| Lasgun | 6 | 5 / no | D12 | 400 | Hitting a shield triggers the Great Convention rule in §2 |
| Laspistol | 4 | 5 / no | D10 | 250 | Same |
| Projectile rifle | 6 | 5 / no | D10 | 200 | |
| Maula pistol | 3 | 5 / no | D8 | 150 | Silent, easy to hide, to 40 m. Darts can carry venom. |
| Stunner | 1 | 5 / 5 | D8 | 200 | Slow pellets: may use Circumvent Shield. Carries sleep drug. |

Ammo is TBE's Supply Die, instead of counting shots.

### Armor and shields

Armor prices are per piece, as in TBE.

| Item | Use TBE's | AP | Price | Penalties |
|---|---|---|---|---|
| Vest (body only) | Leather | 3 | 60 | None |
| Battle dress | Reinforced Leather | 4 | 100 | Stealth, Dodge and Athletics -5 |
| Heavy armor | Scale | 6 | 250 | Stealth, Dodge and Athletics -15, Perception -10 with the helmet |
| Semi-shield | §2 | | 250 | Body and one side. You choose the side each round. |
| Personal shield | §2 | | 500 | You can't fire out |

### Poison

TBE has its own poison format (p.191-192), so I dropped the Only War conversion. A coated weapon holds one dose, spent on the first wound it causes.

| Poison | Resist | If not | Delivery | Onset | Price |
|---|---|---|---|---|---|
| Venom (crysknife, dart) | Endurance DoS vs 6 | A second wound in the same place, 6 WP less your SLs | Coating | Instant | 80 |
| Weak venom | Endurance DoS vs 3 | Same, 3 WP less your SLs | Coating | Instant | 40 |
| Sleep drug | Endurance vs 1 | Pellet: out for an hour. On a blade: -20 to every roll this scene, and a snooper doesn't flag it (D 316). | Pellet or coating | 3 rounds | 40 |
| Residual poison | None. You learn of it later. | You die in a few days without the antidote | In food, once | Stays for life | 400 |
| Chaumas (food), chaumurky (drink) | Endurance DoS vs 10 | A Body wound, 10 WP less your SLs | Swallowed | 1 minute | 150 |

**Residual poison** is a leash. The antidote goes in every meal, and a snooper can't see it. Stop the antidote and you've done the murder (D 152, 214). [NEW price]

**Poison snooper** (100): finds poison in food or drink before you taste it, no roll. A poisoner has to beat the snooper first, or use something it doesn't know.

### Assassin's tools

- **Hunter-seeker** (600): the usual tool, and every noble child learns about it (D 44). Someone hidden nearby steers it with Stealth, against your Dodge. No venom: it burrows. It wounds for 1, and 3 more WP each round until someone cuts it out (Heal). [NEW numbers] It can barely see: stand still, and it needs a Hard (-20) roll to find you. It drifts slowly enough to use Circumvent Shield, at 3 SL.
- **Poisoned tooth** (200): everyone close by, you included, resists Endurance DoS vs 10. A snooper misses it.

### Desert kit

- **Stillsuit** (200): with one, thirst costs nothing for weeks. Without one, take 2 Fatigue for each day in open desert.
- **Bad fit:** 1 Fatigue a day, until someone who knows fixes it (Survival).
- **Thumper** (50): draws a worm away, once. Rules in `DUNE_TRAVEL_DRAFT.md`.
- **Jubba cloak** (30): a tent, a hammock and shade. Counts as Gear.

## 4. What the simulator says

Duel between equals at skill 50. Shots are dodged at 30%. 5,000 fights per cell, 30 rounds at most. Mean rounds, with the share that finish if under 98%:

| Weapon | Nothing | Vest | Battle dress | Semi-shield | Full shield |
|---|---|---|---|---|---|
| Kindjal | 8.6 | 10.3 | 14.3 (75%) | 9.0 | 11.6 (94%) |
| Crysknife, venom | 5.0 | 6.3 | 10.1 (89%) | 5.8 | 7.6 |
| Rapier | 8.4 | 10.2 | 14.3 (75%) | 9.0 | 11.9 (94%) |
| Sword | 6.7 | 8.6 | 12.4 (90%) | 8.9 | 12.4 (88%) |
| Pulse-sword | 6.7 | 7.7 | 8.5 | 9.0 | 12.2 (88%) |
| Laspistol | 3.5 | 4.5 | 6.1 | 6.1 | Never |
| Maula, venom | 2.3 | 3.0 | 4.1 | 3.9 | Never |
| Stunner | 4.1 | 5.3 | 6.6 | 5.7 | 9.7 (96%) |

- **Shields hold:** nothing fast gets through. A stunner can, and ends a shielded fight about two rounds sooner than a kindjal.
- **Venom** takes roughly a third off a shielded duel.
- **Battle dress slows knives badly.** The pulse-sword is the answer to it, and no better than a sword against a shield.
- **Shield over armor:** with armor counting, up to 39% of duels at skill 50 stalled (kindjal against battle dress under a shield). With "finds the gap", they run like any shielded duel.
- **Rapier:** no better than a kindjal on attack. If the defender holds one, duels run about a round longer.

Not simulated: prices, hunter-seeker, swallowed poison, thirst, worms.

Rerun: `python3 sim/dune.py --out sim/out/dune_gear --trials 5000 --set run.skills=[50] --set 'run.weapons=[...]' --set 'run.targets=[...]'`, with names from `sim/dune.toml`.

## 5. Shielded duels, both sides fighting

The tables in §4 have one side attacking, so they overstate length. `python3 sim/duel.py` runs both sides, kindjals and full shields, 4,000 fights per cell. Full table: `sim/out/duel/report.md`.

**At the table,** play it with `play/duel_table.py`, one step at a time. Never run a duel to the end in one go. See solo loop, §7.

Median rounds, with the share done by round 30 if under 98%:

| You v them | No morale | With yielding | With pressing too | Light blade at no surcharge |
|---|---|---|---|---|
| 30 v 30 | 27 (55%) | 25 (57%) | 7 | 11 (90%) |
| 35 v 35 | 11 (90%) | 11 (90%) | 5 | 7 |
| 30 v 50 | 9 (97%) | 9 (96%) | 5 | 7 |
| 50 v 50 | 7 | 6 | 4 | 4 |
| 70 v 50 | 5 | 3 | 3 | 3 |
| 70 v 65 | 4 | 3 | 3 | 3 |

- **Yielding** is TBE as written: a Ferocity test (p.440) when a location is Impaired or half the Death Threshold is gone, and Compel Surrender (p.165). It ends 42% of 50 v 50 duels. The last three columns also use Unbalance.
- **Unbalance** (p.163) doesn't shorten duels. The -20 often lands on the foe's next attack, so it protects you.
- **Pressing** [NEW, adopted]: only when both fighters are under 40. Each round in a row without a wound gives both +10 to attack, up to +30. A wound resets it. The table shows it everywhere for comparison. In play, the 30 v 50 row and below use the yielding column.
- **30 v 30 is rare.** TBE's weakest enemies have 35 (p.437).

**Losing** means dropping in Shock. At 70 v 65 you lose 33% of duels, or 16% if you hold back 3 Resolve to avoid Shock once. Some of those leave you Dying: see solo loop, §7.

Not modelled: talents, Withdraw, Taunt, critical failures.

## 6. Still open

1. **Firearm pace.** The +20 came from Twilight: 2000. Nothing Dune-native has tested it.
