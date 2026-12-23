# Dune gear for TBE: draft v0.1

Each item has three layers:
- **Setting behavior** (Dune: Adventures in the Imperium Core Rulebook): what the item does in the fiction. This always wins.
- **Reference stats** (Only War Core Rulebook): the nearest 40k equivalent's numbers.
- **TBE stats**: provisional. Nothing here is final until the simulator has tested it.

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
| Slow Blade talent | Lowers the Circumvent Shield cost, or lets a crit grant it free. **Open.** |
| Semi-shield | The wearer declares the covered locations (Body plus one side, per DC). Hits there count as a full shield. Attackers reach the gaps with Choose Location or a lucky roll, which uses TBE's two-die hit location directly. **Built** (simulated as Body, L Arm and L Leg). |
| Shield plus armor | Allowed, but the wearer takes TBE's own armor penalties. **Open.** |
| Shielded wearer firing | Not allowed |

**The lasgun-shield interaction stays a setting rule, not a combat mechanic.** Per DC p.23, either the shield or the lasgun explodes (chosen at random) with pseudo-atomic force, and the Great Convention ends the House, and the game. It needs no stat line.

## 3. Item list

Items are listed in DC asset order. Every TBE stat is provisional (`?` = open).

### Ranged

| Dune item | Setting behavior (DC) | OW analog | OW stats | TBE Dmg / Pierce / notes |
|---|---|---|---|---|
| Lasgun (rifle) | Continuous-beam laser with a 30-shot cell. Expensive, sometimes unreliable, and catastrophic against shields. | M36 lasgun | 1d10+3 E, Pen 0, Reliable | 6 / 0 / cell 30 |
| Lasgun (pistol) | Same beam in pistol form | Laspistol | 1d10+2 E, Pen 0 | 4 / 0 |
| Maula pistol | Spring-fired, silent, poison darts, accurate to 40 m. Concealable, Quiet. | Needle pistol | 1d10 R, Pen 0, Accurate, Toxic (5) | 3 / 0 / poison (§3, Poison) |
| Rifle (non-lasgun) | Projectile rifle (the Rifle skill covers it) | Autogun / stub weapons | 1d10+3 I, Pen 0 | 6 / 0 |
| Slow-pellet stunner | Named in DC; behavior vs shields **open** | ? | ? | ? Ask: can it pass a shield? |

### Melee

| Dune item | Setting behavior (DC) | OW analog | OW stats | TBE Dmg / Pierce / notes |
|---|---|---|---|---|
| Blade (dagger, sword, rapier) | Penetrates a shield if used correctly. Plasteel or damasteel. | TBE dagger / rapier / broadsword | TBE native | 1 / 2 (Defensive) / 4; Slow Strike |
| Kindjal | 18-22 cm curved blade that slips through shields. Common among noble Houses. | TBE shortsword (or dagger) | TBE native | 2 / 0 |
| Bodkin | Tiny stabbing blade. Concealable, Quiet. | TBE dagger | TBE native | 1 / 0 (Piercing 5 on a prone or grappled foe) |
| Crysknife | Sandworm tooth, often poisoned, effective against shields. Minimum Quality 1. Sacred. | TBE dagger + poison | TBE native | 1-2 / 0 / poison |
| Pulse-sword | Vibro-blade that disrupts thinking-machine circuitry. Draws worms on Arrakis. | TBE broadsword + OW mono upgrade | TBE 4, OW mono Pen +2 | 4 / 2? |

### Armor and defense

| Dune item | Setting behavior (DC) | OW analog | OW AP | TBE AP |
|---|---|---|---|---|
| Body armor (soldier) | Used by soldiers without shields. Heavier armor raises Difficulty and the complication range on movement. | Flak vest / Guard flak | Body 3 / All 4 | 3 / 4 |
| Heavy armor | Same, heavier | Carapace / TBE mail-plate | 5-6 / TBE 5-7 | 5-6, with TBE's armor penalties (e.g. mail: Stealth, Dodge −10) |
| Jubba cloak | Survival and heat regulation, not protection | none | none | none |
| Stillsuit | Water recovery (survival gear) | none | none | none; it belongs in the survival rules |
| Personal shield | §2 | Force field (reference only) | none | §2 |
| Semi-shield | §2 | none | none | §2 |

### Poison

- **DC:** crysknife poison raises the asset's Quality, and maula darts carry poison.
- **OW Toxic (X):** after damage gets through, the victim makes a Toughness test at −10×X or takes an extra 1d10 that armor can't stop.
- **TBE proposal (speculative):** if a hit draws blood, the victim rolls Endurance at −10×X. On a failure, the poison deals its rating as a Damaging hazard to the struck location.

## 4. What the simulator needs next

1. A **native OW model** (`native_ow.py`), built like `native.py`: d100 with degrees of success, 1d10+X damage, minus AP and Toughness Bonus, against Wounds and critical tables. It checks firearm pacing only, since melee uses TBE's own numbers.
2. ~~A melee path in TBE~~ **Done**: `sim/dune.py` + `sim/dune.toml`. Parry is an opposed roll, with Melee or Dodge as the defense skill. The defender's SL reduce the DoS, which is the existing opposed cascade.
3. ~~Shields~~ **Done**: TBE shield AP, Circumvent Shield, Holtzman full and semi shields. Results are in `sim/out/dune/report.md`.
4. **Calibration order**:
   1. firearms (the T2K anchor checks the keys)
   2. melee vs OW
   3. the Slow Strike cost, so shielded duels last as long as unshielded ones, or longer
   4. poison

## 5. Questions for the designer

1. Do slow-pellet stunners pass shields? (Dune lore suggests yes, but DC's listing doesn't say.)
2. ~~Slow Strike as maneuver or threshold~~ Settled: it is TBE's own Circumvent Shield maneuver.
3. ~~TBE parry~~ Settled: an opposed roll with Melee or Dodge skill.
5. ~~Holtzman CS surcharge~~ Settled: +1 (`keys.holtzman_cs_surcharge`). Light blades are 1.2-1.4x slower against a full shield, broadsword 1.45-1.9x, two-handed longsword 1.7-2.5x.
6. What does the rapier's Defensive trait do? It isn't modelled yet.
4. Shield plus armor: allow it with a penalty, or forbid it?
