# Playtest log

Throwaway characters only. Saves and sealed plans stay outside the repo.

## Session 1

A fallen House Minor and an Agent, on Kaitain. Two daily moves: reading a file, and one audience.

**Worked**
- The D100 scene roll shaped a room without slowing play.
- Settling at 6+ or pushing for 11 was a real choice.
- Secrets cut both ways: using one shows you kept it.

**Fixed after it**

| Gap | Fix |
|---|---|
| A Doom House has nothing for the House rules to run | "A fallen House", House draft §4 |
| `chargen.py --one` left the sheet unfinished | Prints every skill, attributes and what's left to choose |
| Mustered-out secrets had no grade | One is a Fact, two are a Proof |
| A successful lie had no aftermath | "Lies you've told", intrigue draft §2 |
| Is asking a friend a move? | No |
| 1-2 SL on a clue did nothing | They stay banked on that source |
| "One secret per scene" blocked direct questions | It limits what the GM volunteers |
| The goal was asked for too late, spare dice were rolled, too much lore before play | GM rules, solo loop §5 |

**Checked, left alone:** nine skills at 70 looks high, but it matches TBE's own careers when points are spent that narrowly. It's the script's habit. Low skills stay at 20, so that Agent can't run or climb well.

## Session 2

A false lead to protect and a clerk with a count. Two daily moves, both defensive.

- **Worked:** the first lie led to a second, and each fix cost something. Leaning on a fallen House felt final.
- **Watch:** the player only reacted. The next session has to open on something they can go after.

## Session 3

An infiltration as a guest, an audience that went wrong, and a duel at 70 v 65.

- **Worked:** the scene roll turned an empty house into a reception. The duel took 8 rounds and the lead changed hands.
- **Odds:** quoted from a standard fighter. On the real sheet it was 87% to win and 8% to die, so nothing changed. The GM now checks first.

| Gap | Fix |
|---|---|
| Getting out of an infiltration | Free with what fits in a sleeve, one roll for more |
| A critical during an infiltration | One extra Fact |
| Refusing a duel at Status 0 | Those who hear of it drop one stance |
| A loser's stance after a duel | Unchanged, unless you give something back |
| Asking a friend for something costly | One roll, not an audience |

**Checked, left alone:** single social rolls succeed often (10 of 13 over three sessions). Whole audiences don't. At 70/60, holding out for a clean yes fails 42% of the time against someone Hostile and 22% against someone Neutral (`sim/out/intrigue/report.md`).

## Session 4

An old woman with a settlement, a frightened magistrate, and an infected wound.

- **Worked:** finding what moves someone. A promise that became a debt.
- **Player's verdict:** Resolve that refills makes you superhuman. A duel rolled in one go is a result, not a scene. Knowing every number takes the gamble out.

| Gap | Fix |
|---|---|
| Resolve came back every night | In full at the end of an act, 5 for a move spent lying low |
| All 5 Attribute points went into Resolve, for 20 | 14 at most at creation. The Attribute table is in the chargen draft. |
| The sheet left out what the two Ability Scores give | One Expertise level and one Talent each, now printed |
| The duel was rolled to the end without the player | `play/duel_table.py`, one step at a time |
| Odds, totals and thresholds were all shown | Fog: your side open, theirs in words |
| Traits were named but never used | Chosen at creation, offered in play, pay 1 XP a session |
| Expertise wasn't used at all | On the sheet, in both dice scripts, and in what XP buys |
| Experience piled up with nothing to buy | Costs and pace in solo loop, §3 |
| Nights were skipped | A step in every turn |
| Bonuses and extra SLs for the same argument | One or the other, +30 at most |

**Not tested:** contest, travel, Suspicion Die, House fortunes, death, and all the fixes above.

## Rules audit, before session 5

All sources and drafts read for gaps, then every must-have checked a second time. Fixed:

- **Contests:** results by lead, critical failures, the same-skill rule for a whole side, one published secret a side. A hearing procedure with witnesses. Skills for opponents.
- **Goals, acts and setup:** a form for goals, what ends an act, a setup order that passes its own ready check.
- **The enemy's plan** has a "Stopped if". The save is split into an open and a sealed file.
- **Wounds and dying:** treated once, infection, sepsis, the Dying clock, who can help.
- **Scripts:** death came one point early. A useless arm, a dropped blade and a stunned head had no effect on turns. Sword and pulse-sword crashed. All fixed, tables rerun.

## Session 5

An enemy with a fair offer, a lie confessed, and the hearing. The act ended with its goal won.

- **Worked:** the three-layer offer. One leverage for what moves someone. The enemy's last step landing in the middle of a settled deal. The hearing as a scene, one voice at a time.
- **Resolve per act held up:** 8 left at the start, 0 at the end, all of it chosen.

| To look at | Why |
|---|---|
| The hearing ran one way | The player's side has five rolls and the other side three. A Hard opponent rolled well every time and still finished on 0. |
| A cut against a low count is partly wasted | Nothing drops below 0, so building is nearly always better for whoever is ahead |
| "Something more" is left to the GM | A short list to pick from might help |
| The player had to ask what the hearing was about | Say the stakes in plain words when the enemy's plan starts, and again before the offer |

**Not tested:** a lost hearing, Dying, wound treatment as rewritten, travel, the Suspicion Die, House fortunes.

**Fixed after:** both sides get the same number of turns, the judge's liking counts once a side, answering earns +1 SL, "something more" has a list, and the GM says the stakes twice. The prose read as an English village, so there's now a voice guide (`DUNE_VOICE_DRAFT.md`). None of this has been played.

**Checked against three novels:** see `DUNE_CANON_CHECK.md`. Six rules changed. None has been played.
