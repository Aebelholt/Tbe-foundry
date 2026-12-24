# Dune character creation on TBE: draft v0.2

Roll the House first. Its last event is the crisis. Then roll the life that leads there. TBE sets the budget, the life path decides where it goes.

Every number is tunable: `sim/house.toml` and `sim/chargen.toml`.

**Sources**
- **TBE** core p.78-116: steps, points, backgrounds, age, Status.
- **T2K** Player's Manual p.30-39: the term loop and the war roll.
- **CT** (Traveller Book 1) p.9-14: enlistment, draft, survival, mustering out.
- **SIFRP** (A Song of Ice and Fire RPG) ch.6: House resources and history.
- **DC** (Dune: Adventures in the Imperium core) p.86-98: House type, domains, enemies. p.108-121: factions, archetypes. DC wins over the other game books. Frank Herbert's novels win over DC.
- **Enc** (The Dune Encyclopedia) p.473-474, 519-521, 661-662: class, Mentats, Suk. Colour only.

**Tags:** [TBE], [T2K], [CT], [SIFRP] and [DC] are rules as sourced. [NEW] is my proposal, not agreed.

## The House

`python3 sim/house.py --type Minor` does all of this.

1. **Type** [DC]: Nascent, Minor, Major or Great. The smaller the House, the more one agent matters.
2. **Domains** [DC]: what it sells. Minor has one primary, one secondary.
3. **Seven resources** [SIFRP]: 7D6 each for Defense, Influence, Lands, Law, Population, Power, Wealth.
   - By type [NEW]: Nascent -10, Major +10, Great +20.
   - Then place four extra D6, two at most on one resource. SIFRP gives each player one.
4. **Founding** [SIFRP, Dune eras NEW]: D6 for age. Older Houses have more history. Nascent is always New.
5. **History** [SIFRP]: 3D6 per event. The first is the House's origin. **The last is the crisis.**
6. **Enemies** [DC]: number by type, then D20 for hatred and D20 for reason.

| 3D6 | Event | As the crisis [NEW] |
|---|---|---|
| 3 | Ascent (gain) | A step up in rank is on the table, and someone just as entitled was passed over. |
| 4 | Catastrophe | Blight, storm or plague. There isn't enough left for everyone the House promised to keep. |
| 5 | Conquest (gain) | The House holds a fief it took. The people living there want it back. |
| 6 | Defeat | The House lost, and the terms are being read aloud this week. |
| 7 | Descent | The accounts are empty. A creditor will save the House, for a price it can see coming. |
| 8 | Doom | The House falls. What survives is whoever got out, and what they carried. See `DUNE_HOUSE_PLAY_DRAFT.md` §4. |
| 9 | Favor (gain) | Someone far above has singled the House out. The first favor is now being called in. |
| 10 | Glory (gain) | One person made the House's name. That person has just died, vanished or changed sides. |
| 11 | Infrastructure (gain) | The House built something others need. They would rather own it than rent it. |
| 12 | Invasion or revolt | Armed people are in the House's halls, and some of them used to work there. |
| 13 | Madness | The head of the House gives orders that can't be right, and is sometimes right. |
| 14 | Scandal | It came out. Half of it is true. |
| 15 | Treachery | Someone inside opened the door. They had a reason. |
| 16 | Victory (gain) | The House won, and now has to hold what it won with fewer people. |
| 17 | Villain | One of the family did something unforgivable, and it worked. |
| 18 | Windfall (gain) | Sudden wealth, a find or a match. Everyone now has a claim on it. |

**Resource changes** per event are in `sim/house.toml`. Doom, Glory, Scandal, Madness and Infrastructure follow the book. The text scan lost the columns for the rest, so I set those by meaning. Check them against your copy if exact numbers matter.

### Name the crisis

Running the House after this: `DUNE_HOUSE_PLAY_DRAFT.md`.

Answer four questions before you roll a life:

1. What is lost, or about to be?
2. Who gains? Start with the House's enemy. A Nascent House makes its first one here.
3. What are they right about?
4. What has to be decided this week?

If the event was a gain, the crisis is whoever wants to take it away.

## The steps

1. **Concept.** One line. One skill at 30 in each category, the rest at 20. Two Ability Scores. 5 Attribute points. Everyone is Human. [TBE]
2. **Homeworld.** Sets your background and language. Roll the place in `DUNE_HOMEWORLD_DRAFT.md`.
3. **House and birth rank.** Sets allegiance and Status.
4. **Faction**, if any. One at most. [DC]
5. **Origin and Youth events.** One roll each. [TBE]
6. **Career terms.** Repeat until the crisis. [T2K, CT]
7. **The crisis.** Ends the path and starts the campaign.
8. **Finish.** Muster out [CT], then Recent event, age, leftover points, one Talent, three Savvy skills, traits, and three goals (solo loop, §2). [TBE]

Don't forget the TBE Human bonus: one Savvy skill, one Expertise level, one Talent.

**Attributes** [TBE, p.87-88]: everyone starts with Max Resolve 10, Initiative +10, Toughness 0 and Death Threshold 20. Lethality Level is a third of Death Threshold, rounded up. Spend 5 points:

| 1 point buys | Limit at the start |
|---|---|
| +2 Max Resolve | **14** [NEW] |
| +1 Initiative | none |
| +2 Death Threshold | none |
| +½ Toughness, so 2 points for +1 | none |

After that, Talents raise them, at 5 XP each: Inner Strength (+1 Resolve), Combat Awareness (+1 Initiative), Tough (+1 Toughness), Not Today, Death (+2 Death Threshold).

**Ability Scores** [TBE, p.86]: Strength, Dexterity and the rest have no numbers. Pick the **two** your character is gifted in, or roll 1D6 twice. Each one gives:

- **+5** to every skill on its line
- **one Expertise level** in one of those skills
- **one Talent** off its line
- **a descriptor**, a word like Nimble or Shrewd. It works as a trait that can only help.

| D6 | Score | Skills (Dune names) | Talents |
|---|---|---|---|
| 1 | **Strength** | Melee: Medium, Melee: Heavy, Thrown, Athletics, Pilot, Intimidate | Powerful Blow, Sweeping Attack, Strong Back |
| 2 | **Dexterity** | Dodge, Melee: Light, Firearms, Ride, Sleight of Hand, Stealth | Combat Awareness, Quick and Quiet, Quickdraw |
| 3 | **Constitution** | Might, Endurance, Survival, Track, Craft: Practical | Enduring Watch, Not Today Death, Mettle |
| 4 | **Intelligence** | Locks & Traps, Protocol, Wit, History, Forbidden Tech, Commerce, Common Lore | Tactician, Travel Planner, Inner Strength |
| 5 | **Wisdom** | Perception, Willpower, Insight, Craft: Artistic, Faith, Heal, Ecology | Combat Awareness, Fearless, I See Your Mind |
| 6 | **Charisma** | Deceive, Inspire, Perform, Persuade, Seduce, Streetwise | Feint, Press the Point, Allow Me To Introduce |

**Expertise** [TBE, p.54] is a floor under a success: Ex2 gives at least 2 SL, Ex3 at least 3. It does nothing on a failure. Write it beside the skill.

**Traits** [TBE, p.110]: pick two or three. They get you into trouble, and trouble pays experience (solo loop, §3).

No skill passes 70 before play. Magic skills and the Godbound and Spellweaver careers are out.

## Homeworld

Pick a world, then the TBE background that fits the life you had there. The world is flavour and language. The background carries the numbers.

| Background [TBE] | Example fit [NEW] |
|---|---|
| Civilized, Urban | Giedi Prime, Kaitain, Ix, Richese, Arrakeen |
| Civilized, Rural | Caladan, Poritrin |
| Barbarian | Fremen sietch |
| Wanderer | Smuggler crews, Guild-side families |

**Any world works.** For one that isn't in canon, or a canon world's court and villages, use `DUNE_HOMEWORLD_DRAFT.md`. You can go back to it in play: see `DUNE_TRAVEL_DRAFT.md` §3.

**Language [NEW]:** Galach 70, plus one other at 20. Fremen swap them: own tongue 70, Galach 20.

## House and birth rank [NEW]

Were you born under the House you rolled, sworn to it later, or raised by its enemy? Then set your rank. TBE's optional Status rule becomes core.

| Birth rank | Status | Comes with |
|---|---|---|
| Bondsman (*pyon*) | 0 | A world you may not leave. By law you belong to it, not to a person. [D 340] |
| Freedman or artisan | 1 | Nothing owed |
| Merchant family | 2 | A debt or a partner |
| House Minor, cadet line | 3 | A duty, and a rival House |

House Major heirs sit at TBE Status 8 or 9, so they're out for a starting character.

## Faction [DC]

Bene Gesserit, Mentat, Suk, Guild Agent or Fremen. DC allows one per character and asks for a mandatory talent. Here:
- It fills your House slot or sits beside it. Two loyalties means two sets of orders.
- **School factions** (Bene Gesserit, Mentat, Suk, Guild): your first term is the matching career. You've been at the school since you were small (D 5, 31). At 18 you're placed, not enrolled.
- **Fremen:** Barbarian background. No fixed career.
- The mandatory talent uses up your first career Talent, whether or not you were promoted.

**The talents** are in `DUNE_TALENTS_DRAFT.md`. Later promotions can buy from your faction's list.

## Career terms

Each term:

1. **Get in.** A new career needs its entry, then a roll on its enlist skill at +20. Once in, you stay without rolling. [CT, TBE roll]
   - **Fail, and the House places you.** D6: 1-2 Soldier, 3 Artisan, 4 Factor, 5 Courtier, 6 you ran, Smuggler. The draft ignores entry.
   - Soldiers and faction schools always get in.
2. **Spend 50 points.** 20 in the lead category, 15 in the second, 15 across the other two. [NEW split, TBE total]
3. **First term in a new career:** one custom -wise or Language at 20. Twice at most.
4. **Survive.** Roll the better of the career's two survival skills at +20. [CT]
   - **Fail:** roll a mishap. No promotion, no benefit roll, the term lasts D3 years, and that career is closed to you. You keep the points.
5. **Promotion**, if you survived. Pick one skill you raised this term and roll it. No Resolve.
   - **Success:** the first two give a Talent from the lead category. Later ones give +1 Status.
   - **Success on doubles:** also gain a Patron or Friend.
   - **Failure on doubles:** gain a Rival or Adversary.
6. **Age D6 years.** You start at 18.
7. **Roll D8 for the crisis.** Lower than the number of terms completed, and it hits. Six terms is the most.

You don't die in creation. CT allows injury instead of death, and I took that option.

### Mishaps [NEW]

| D6 | Mishap |
|---|---|
| 1 | **Old wound.** Name the place. It hurts when it matters. |
| 2 | **Blamed.** -1 Status, never below 0. |
| 3 | **Enemy made.** Gain an Adversary. |
| 4 | **In debt.** Someone paid for your recovery. They're now a Patron, and they own the favor. |
| 5 | **Someone died for you.** Name them, and who they left behind. |
| 6 | **You saw something.** It's a secret about your House. |

### Careers

| Career | Lead / second | Entry [NEW] | Enlist | Survive | DC archetypes it covers |
|---|---|---|---|---|---|
| Soldier | Combat / Adventuring | None | Always in | Dodge or Endurance | Warrior, Sergeant, Tactician |
| Swordmaster | Combat / Social | One earlier term, any Melee 50 | Melee: Light | Melee: Light or Dodge | Duelist, Commander |
| Assassin | Adventuring / Combat | One earlier term, a House | Stealth | Stealth or Dodge | Infiltrator, Protector |
| Smuggler | Adventuring / Social | None | Streetwise | Sail/Boat or Stealth | Smuggler, Messenger |
| Desert Guide | Adventuring / Lore | Arrakis homeworld, or Survival 50 | Survival | Survival or Endurance | Scout |
| Agent | Social / Adventuring | A House or faction | Deceive | Deceive or Stealth | Spy, Envoy |
| Courtier | Social / Lore | Status 2 | Protocol | Protocol or Insight | Courtier, Herald, Steward |
| Troubadour | Social / Lore | None | Perform | Perform or Wit | Empath, Entertainer |
| Factor (trade) | Lore / Social | None | Commerce | Commerce or Insight | Merchant, Strategist |
| Artisan | Lore / Adventuring | None | Craft: Practical | Craft: Practical or Endurance | Analyst |
| Physician | Lore / Social | Heal 40 | Heal | Heal or Willpower | Scholar |
| Mentat | Lore / Adventuring | Faction, first term | Always in | Willpower or Perception | Analyst, Scholar |
| Bene Gesserit | Social / Adventuring | Faction, first term | Always in | Willpower or Insight | Any |
| Guild Agent | Social / Lore | Faction, first term | Always in | Protocol or Commerce | Envoy, Courtier |

Suk doctors take Physician and get in without entry or roll.

**After a mishap in a faction school** you leave the school but keep the faction and its Talent.

**Changing class:** Enc names three ways up: soldiering, Mentat or Suk talent, and trade money. So Soldier, Factor and the schools are open at Status 0. Courtier isn't.

## The crisis

It is the last event in your House's history. Everyone's path ends in the same one. Mishaps, Patrons and Rivals are the hooks that tie you to it.

## Finish

**Points.** Everyone spends 200 career points plus TBE's 100 free points.
- **Fewer than four terms:** spend the missing terms' 50 points each, split 20 / 15 / 15 as before. No career, roll or ageing.
- **Terms five and six** are paid from the free 100.
- **Talents:** if promotions gave you fewer than two, take the missing ones from Adventuring or Miscellaneous.

**Age** [TBE bands, NEW cut-offs]

| Band | When | Effect |
|---|---|---|
| Young | 25 or less, four terms at most | 70 free points instead of 100, Endurance +20, DT +1 |
| Adult | Everyone else | None |
| Old | 40 or more | 30 extra Lore points, +1 Expertise, Endurance -20, DT -2 |

So "fixed at 300" means 270, 300 or 330 by age, as TBE prices it.

### Mustering out [CT]

One benefit roll per term survived. Add one with 1-2 promotions, two with 3 or more. Three rolls at most go on coin.

Roll D6, +1 with three or more promotions. Use the column of any career you survived a term in.

| Roll | War | Road | Court | Bench | Coin |
|---|---|---|---|---|---|
| 1 | Passage off-world | Passage off-world | Passage off-world | Passage off-world | 5 |
| 2 | Body armor | Stillsuit or survival kit | Court dress and letters | Fine tools | 10 |
| 3 | A fine blade | Maula pistol | A hidden blade | A small library | 20 |
| 4 | Semi-shield | A safe house | An invitation that still stands | A workshop or a room of your own | 40 |
| 5 | Personal shield | A contact in every port | Someone's secret | A debt owed to you | 60 |
| 6 | A loyal comrade | Share in a hauler, with debts | +1 Status | +1 Status | 100 |
| 7 | +1 Status | An ornithopter, with debts | A retainer | A CHOAM share, a sliver | 150 |

- **War:** Soldier, Swordmaster, Assassin. **Road:** Smuggler, Desert Guide, Guild Agent. **Court:** Agent, Courtier, Troubadour, Bene Gesserit. **Bench:** Factor, Artisan, Physician, Mentat.
- **Someone's secret** is a Fact. Rolled twice, it's a Proof about one person.
- **Repeats:** trade up in quality, or clear part of the debt on a craft.
- **Craft** stay in-system. Only the Guild crosses between stars.
- **Coin** replaces TBE's career silver, one for one.
- **Everyone** also has clothes, a knife and the ordinary tools of their last career.

**Stats and prices** are in `DUNE_GEAR_DRAFT.md` §3. Body armor is the vest. A hidden blade is a bodkin. A maula pistol comes with a D8 ammo die.

## TBE skills in Dune [NEW]

| TBE | Dune |
|---|---|
| Missile | Firearms |
| Sail/Boat | Pilot |
| Arcana | Forbidden Tech (Ix, Tleilax, Holtzman) |
| Divinity | Faith |
| Ancient Lore | History |
| Naturewise | Ecology |

All others keep their names. The Life Event tables still work: ignore the magic and Piety options and take the ordinary skill. Reroll Recent 99, the one entry with nothing else to offer. Reread the fantasy fiction as you roll.

## Tested

`python3 sim/chargen.py` rolls 2,000 lives per career. `python3 sim/house.py --check` rolls 5,000 Houses per type. Reports: `sim/out/chargen/` and `sim/out/house/`.

- **Length:** 4.1 terms on average, starting age 32.
- **Budget:** identical inside each age band, mishaps and drafts included.
- **Draft:** a third of those who roll to get into their first career are turned away.
- **Mishaps:** 45% of lives have at least one.
- **Talents:** 74% earn both through promotion.
- **Power:** a focused character ends with 6 to 9 skills at 70. TBE's own careers give 8 to 9 with the same spending habit.
- **Houses:** a Minor House averages 23 per resource over 4 events. The crisis is a gain 43% of the time, Doom 10%.

**Limits:** points follow a fixed list, and entry gates, faction rules and Life Events aren't modelled. It checks the budget, not whether the lives are interesting.

## Sample (rolled, and invented)

**House**, `sim/house.py --seed 4`. A House Minor a few centuries old. It trains religious workers, and factory hands on the side.
- Descent, Madness, Favor, then **Scandal**.
- Influence 7, Population 36, Wealth 22. Crowded, and nobody at court returns its messages.
- One enemy House, disliked, over competition.
- **Crisis:** it came out. Half of it is true.

**Life**, `sim/chargen.py --one Agent --seed 2`.
- **Agent, 18-21.** Promoted, gained a patron.
- **Agent, 21-23.** Mishap: saw a secret about the House. Out.
- **Turned away** as a desert guide, drafted as a **Soldier, 23-39.** One rival, three promotions.
- The Scandal breaks at 39. Leaves with 160 coin, three fine blades and a hidden one.

The rolls link up: the secret from the second term is the half that's true.

## Open

1. **Which House, and what year?** Roll or choose. I haven't assumed either.
2. **Age rolls.** T2K also wears down attributes with age. I left it out because TBE's Old band already charges for it.
