# Alignment check: what we are building

Mark each line ✅ (agree), ✏️ (correct it) or ❌ (wrong).

## 1. Pyramid

**Main point:** a solo-playable Dune campaign that uses TBE as its only resolution engine. Its gear and combat keys are proven by simulation, so fights follow the setting's logic (shields reward the slow blade, lasguns are taboo) and their pace is predictable before play.

**Supporting lines**

1. **Engine: TBE core, unchanged.** That means the d100 roll, success levels, crits, the opposed roll, two-die hit location, wounds, Shock and the death threshold.
   - Implemented in `sim/tbe.py` and checked by 40 tests.
2. **Setting truth: Frank Herbert's novels, then Dune: Adventures in the Imperium.** They decide what exists and how it behaves. Its 2d20 system is not used.
   - Sources: DC p.23 (lasguns and shields), p.174 (skirmish), p.194-196 (assets).
3. **Numbers come from the nearest proven source:**
   - Melee comes from TBE's own weapon table: Dmg and maneuver costs (CL, CS, Dis, T).
   - Firearms are anchored to the T2K rifle (Dmg 6).
   - Armor converts from Only War, 1:1.
   - Only War gives numbers only. Its engine isn't used.
4. **Shields:**
   - **Holtzman shield:** stops all ranged damage. Melee gets through only with Circumvent Shield, at the weapon's CS + 1.
   - **Semi-shield:** covers declared locations.
   - **Lasgun hitting a shield:** the Great Convention event, which is a setting rule, not a combat result.
   - Evidence: `sim/out/dune/report.md`.
5. **Validation: simulate before playing.** There is no reference engine yet, so we judge slowdown ratios against an unshielded target.
6. **Play layer (later):** the master spec's GM rules plus the solo kit's loop of adapter, `ready` checks, saves and recorded rulings. Drafted in `DUNE_SOLO_LOOP_DRAFT.md`.

## 2. Scope line

| In (as I understand it) | Out | Unsure, you decide |
|---|---|---|
| Personal combat: duels and skirmishes | Dune's 2d20 dice, Momentum and Threat, and mass battle | |
| Gear stats and shields | Only War's combat engine | |
| Poison, desert hazards, worms as Damaging hazards | Copyrighted book text in the repo | |
| Running the House: monthly fortune, troubles, one order (`DUNE_HOUSE_PLAY_DRAFT.md`) | | |
| Solo play with an LLM GM | | |
| Many worlds: homeworlds can be visited, and Arrakis is one of them (`DUNE_TRAVEL_DRAFT.md`) | | |
| Intrigue and espionage: TBE ch.13 plus a web, secrets and an enemy plan (`DUNE_INTRIGUE_DRAFT.md`) | | |
| Character and House creation: TBE budget, T2K and Traveller life path, rolled House history (`DUNE_CHARGEN_DRAFT.md`) | | |

## 3. Assumption ledger

**Confirmed by you**
- TBE is the engine.
- Slow Strike is TBE's Circumvent Shield maneuver.
- Holtzman shields add a +1 surcharge.
- A blade that circumvents a Holtzman field ignores worn armor.
- Pressing: when both duelists are under 40, each round in a row without a wound gives both +10 to attack, up to +30.
- Infiltration: the first Suspicion hit is a warning, the second means caught.
- The enemy's plan is written before play and stays sealed from the player.
- The campaign isn't only about Arrakis.
- An intrigue turn is a week, or a day when the story stays in one city. Fixed for the act.
- A trip between worlds uses the turn's move.
- Dead is dead.
- The GM rolls with `play/roll.py`: open rolls shown, plan rolls sealed.
- Duels between equals at skill 50 should run about 6 rounds.
- Dune canon (the novels, then *Adventures in the Imperium*) beats any TBE or Only War number.
- Parry is a Melee or Dodge roll, and the defender's SL reduce the DoS.
- Stepped DoS against armor (from T2K).

**My inference, not yet confirmed**

| # | Assumption | Where it lives |
|---|---|---|
| A1 | Lasgun Dmg 6, using the M16A2 anchor | `dune.toml` |
| A2 | The +20 firearm bonus carries over from T2K | `dune.toml` |
| A3 | Armor AP = Only War AP | gear draft |
| A4 | Kindjal and crysknife = shortsword, bodkin = dagger, venom separate | `dune.toml`, gear draft |
| A5 | A semi-shield covers the Body plus one side, with the head always open | `dune.toml` |
| A6 | Test duels are between equals: the defender parries at the attacker's skill | `dune.toml` |
| A7 | One attack per round. Initiative, Move and Charge aren't modelled. | `dune.py` |
| A8 | A fight ends at Shock or death | `dune.toml` |
| A9 | DT 20, Toughness 0 (TBE starting human) | `dune.toml` |
| A12 | Stunner pellets can circumvent a Holtzman field | `dune.toml`, gear draft |
| A17 | House play tagged [NEW]: troubles, leaning, successor | `DUNE_HOUSE_PLAY_DRAFT.md` |
| A16 | Travel additions tagged [NEW]: passage prices, world cards, Danger Die | `DUNE_TRAVEL_DRAFT.md` |
| A15 | Solo loop additions tagged [NEW] | `DUNE_SOLO_LOOP_DRAFT.md` |
| A14 | Intrigue additions tagged [NEW] | `DUNE_INTRIGUE_DRAFT.md` |
| A13 | Faction talent mechanics | `DUNE_TALENTS_DRAFT.md` |

## 4. Pre-mortem: if this fails, it fails here

1. **Low-skill duels drag.** *Update: mostly a flaw in the one-sided test. See gear draft §5.* At 30% against 30%, only a quarter of attacks hit, and an unshielded duel lasts 12-14 rounds. With shields, two thirds of fights don't end within 30 rounds. The master spec calls the lull the thing that kills a solo game.
2. **Dune is mostly intrigue, and we've only built combat.** *Update: intrigue is drafted, not played.* If the campaign lives in courts and plots, the proven part is the smaller part.
3. **The firearm numbers were tuned to 4e, not to the setting.** That's fine while lasguns are rare, but it's weak if firearms matter.
4. **Light blades could dominate everything.** They're cheap to circumvent with and strong against shields, so heavy blades might never be worth carrying.

## 5. Proposed definition of done (v1)

- Every gear item has TBE stats with a source or a recorded ruling.
- Shielded and unshielded duels at skill 50 end in about 6 rounds (set by you; met with shields, median 6; unshielded not rechecked two-sided).
- Skill-30 fighters don't stall, or stalling is an accepted feature with a way out (Withdraw, Compel Surrender).
- One full solo session is played with the kit loop, and its scorecard is filled in. *Three played, see `PLAYTEST_LOG.md`. Contest and travel still to try.*
