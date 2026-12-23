# Dune intrigue on TBE: draft v0.1

Secrets get you into rooms. Rooms get you secrets. Meanwhile, the enemy's plan moves.

**Tags:** [TBE] is as written, ch.13, p.248-269. [DC] is the idea from the Dune core, p.176-187, without its dice. [NEW] is mine, tunable and unplayed. Odds come from `sim/intrigue.py`.

**When to use it:** you want something specific, and failing would hurt. Otherwise, one roll or none. [TBE]

## 1. The web [DC, card NEW]

Every person, group, place or event that matters gets a card. Draw a line between two cards when one can get you to the other. Start with five. Add a card only when play calls for one.

| On the card | |
|---|---|
| **Wants** | One line |
| **Hides** | One secret, or "ask" until you find out |
| **Right about** | Needed for any enemy |
| **Stance** | Hostile, Wary, Neutral or Friendly |
| **Reaction** | One approach that works on them, one that backfires |

- **You can only reach** cards linked to one you already have. New links come from clues, favors and introductions.
- **Rank matters.** Someone 3 or more Status above you won't see you without an introduction.
- **Events** are cards with a date. When the date passes, the card is gone.

## 2. Secrets [TBE leverage, grades NEW]

| Grade | Leverage | |
|---|---|---|
| **Rumor** | 1 | May be false. Find out when you use it. |
| **Fact** | 3 | You know it. You can't prove it. |
| **Proof** | 5 | A document, a witness, a body |

A secret does one of these at a time:

- **Press.** Spend its leverage for +10 a point, up to +30 on a roll, against the person it concerns or someone who cares. Now they know that you know.
- **Hold.** Tell them you have it, and don't use it. They won't move against you openly. They will try to get it back.
- **Trade.** Swap it for a secret of the same grade, an introduction or a favor.
- **Publish.** It's spent, for a head start in a contest: Rumor 1 SL, Fact 3, Proof 4. The one it ruins becomes an Adversary.
- **Use it as a way in.** Lowers security one step, if it fits the place.

### Lies you've told [NEW, from the first test]

A lie that works becomes a secret about you. Write down who believes it, and what would prove it wrong.

- It starts as a **Rumor**. It goes up a grade each time the proof, or someone who has seen it, comes within reach of a person who'd care.
- **At Fact,** the one you lied to hears. What they gave you is withdrawn, and their stance drops to Hostile.
- **At Proof,** your enemy has it.
- **Confess first,** and their stance drops one step instead. You keep what they gave you, for a price.

## 3. Three kinds of scene

### Audience: you want something from someone [TBE, static encounter p.252]

- Speak, then roll the Social skill that fits what you said. Add up your SLs.
- Change approach after a failure, and never use one skill three times running.
- **Tolerance by stance** [NEW]: Hostile 2, Wary 4, Neutral 5, Friendly 7. Playing solo adds 2. [TBE]
- **Timer Die:** halve Tolerance, rounding up. After each roll, D10 plus that number. Equal to or under the rolls so far, and they end it, with your SLs halved.
- **You can stop any time** and take what you have.
- **Solo, the GM keeps the count** [NEW]: you see your own roll and its SLs, never the total, the Tolerance or the Timer Die. The room tells you how it's going, and gives one clear sign when patience starts to run out.
- **1 leverage buys a straight answer:** how close am I, or how long have I got? [NEW]
- **A good argument** gives a bonus or extra SLs, never both. All bonuses on a roll together stop at +30. [NEW]

| SLs | Result |
|---|---|
| 0-5 | No. Their stance drops one step. [NEW] |
| 6-10 | Yes, for a price |
| 11-15 | Yes |
| 16+ | Yes, and something you didn't ask for |

**A friend** needs one roll, not an audience, when you ask for something that costs them. 1-2 SL is a small help, once. 3 or more is what you asked for. [NEW]

### Contest: you and a rival, in front of someone who decides [TBE, competitive encounter p.254]

- Take turns. SLs build your case or cut theirs. First to 15 wins.
- If the judge leans one way, that side starts with 1-4 SLs.
- **Stakes** [NEW]: lose in public, lose 1 Status. Beat someone of higher Status in public, gain 1.

### Infiltration: you go where you shouldn't [TBE, investigation p.268, Suspicion Die p.269]

- Roll whatever skill fits the moment. Every 3 SLs is one clue. SLs left over stay on that source for next time.
- After the allowed failures, roll D10 after every roll. Equal to or under the rolls so far, and you're noticed.
- **First time, you're suspected. Second time, you're caught.** [NEW, settled. TBE catches you on the first.]
- **You can leave** any time before that, and keep your clues.
- **Getting out** [NEW, from the third test] is free with what you know and what fits in a sleeve. Carrying something bigger is one more roll. If it fails, you're out, but you choose: drop it, or be suspected. If you already were, you're caught.
- **A critical success** [NEW] also gives you a Fact you weren't looking for, about the place or someone in it. Once per infiltration.

| Security [NEW] | To reach the goal | Failures allowed | Rolls |
|---|---|---|---|
| **Lax** | 6 SL | 3 | As normal |
| **Guarded** | 9 SL | 2 | As normal |
| **Tight** | 12 SL | 1 | -10 |

- **A way in** lowers security one step: a pass, a bribed guard, a secret about the place.
- **Core clues are free.** If you look in the right place, you find it. Rolls buy the rest. [TBE p.423]

### Sending someone else [DC, numbers NEW]

An agent infiltrates for you with skill 50, one scene per turn. If caught, you lose the agent, and someone learns who sent them. You need a reason they'd go: pay, a debt or a secret you hold.

## 4. The enemy's plan [NEW]

Write it before you start. Four to six steps, each **because of** the one before.

- Each step says **what they do** and **what trace it leaves**. The trace is a free clue.
- The last step is what happens if you don't stop them.
- **Right about:** one line you couldn't honestly argue with. It stays true at the end, whoever wins.

**When it moves**
- At the end of each intrigue turn, roll D10. Equal to or under the turns since the last step, and the plan advances. That's about every 3 or 4 turns.
- It also advances at once when you're caught, or lose a public contest to them.

**How you push back**
- Knock out what a step needs, and they have to go around it. Rewrite the next step. Don't delete the plan.
- **Before the last step, they make you an offer.** It should be worth taking.

## 5. An intrigue turn

One turn is **a week**, or **a day** when the story stays in one city. Choose when an act starts. It holds until the act ends or you leave the city. In solo play this is your loop.

1. **Ask:** what am I trying to get, and who stands closest to it?
2. **Move once:** an audience, a contest, an infiltration, or lying low.
3. **Write what changed:** a secret, a link or a stance. If nothing changed, you were in the wrong room.
4. **Roll for the plan.**

- **Lying low:** do one: get back 5 Resolve, brief an agent, or mend one stance by a step with a gift or favor.
- **Not everything is a move.** What a friend would tell you anyway is free, in the scene you're in. A move has something at stake.
- **Unknown answers:** use TBE's own oracle, Ask the Weave (p.486). For a Rumor, ask "Is it false?" at 50/50.
- **The Spread test** falls out of step 3: did the turn move you closer or further?

## 6. When it turns to blades

- **Draw in an audience and it's over.** Your SLs are lost. [TBE p.259]
- **Challenge.** An insult in public can be answered with a duel. Use the duel rules in the gear draft, §5. Refusing costs 1 Status. At Status 0, everyone in the web who hears of it drops one stance instead. [NEW]
- **After a duel** [NEW]: the terms are kept, whoever lost. The loser's stance stays where it was. Give back something you won, or could have used, and it rises one step.
- **Kanly** [DC]: a declared feud, with rules on weapons and on who may be harmed. Break them, and your enemy starts the Landsraad contest with 4 SLs. [NEW]
- **Poison** is an infiltration. Reaching the goal delivers it. The snooper is part of the security.

## 7. Dune in the room [NEW]

- **Truthsayer:** a lie told in front of one is known. No roll. You can still mislead with true words: Protocol or Wit at -20.
- **Voice:** resolves at once, outside the count. The audience ends, and they turn Hostile when they realize. That matches TBE on mind magic (p.259).
- **Prediction:** a Mentat can name the plan's next step. If it's right, the Favor counts against that step.
- **Hyperawareness:** good for reading a card's *Reaction* or *Hides*.
- **Guildsman:** the meeting it buys counts as an introduction.

## 8. The odds

**For the GM and for tuning.** Skip this section if you'd rather play in the fog.

A character with 60 in their best skill for the job and 50 in the next.

| Audience | Bold: hold out for 11 | Cautious: take 6+ when it gets risky |
|---|---|---|
| Hostile | 36% yes, else no | 5% yes, 57% for a price |
| Wary | 46% yes, else no | 9% yes, 63% for a price |
| Wary, with a Fact | 61% yes, else no | 22% yes, 62% for a price |
| Neutral | 57% yes, else no | 19% yes, 61% for a price |
| Friendly | 65% yes, else no | 29% yes, 56% for a price |

| Contest against | Win |
|---|---|
| 50/35 | 76% |
| 65/50 | 42% |
| 65/50, after publishing Proof | 60% |
| 80/65 | 18% |

| Infiltration, pressing on when suspected | Skill 60 | Skill 70 | TBE's one strike, skill 60 |
|---|---|---|---|
| Lax | 89% | 97% | 80% |
| Guarded | 67% | 85% | 53% |
| Tight | 19% | 40% | 9% |

- **A Fact is worth about 15 points** in an audience.
- **Tight security is a wall** until you find a way in. That's deliberate.
- **At 40, take the price.** Holding out works 9% of the time with a Neutral. Settling gets something 33% of the time.

Not tested: the plan's pace in play, agents, Status swings, Special Reactions.

## 9. Open

1. **How hard should the plan push?** Dropping the D10 to a D8 makes it move faster.
