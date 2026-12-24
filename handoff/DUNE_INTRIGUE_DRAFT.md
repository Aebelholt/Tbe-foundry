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
| **Can't do without** | Factions, and the three who matter at your own court (`DUNE_HOMEWORLD_DRAFT.md`, §4). One route, resource or relationship. [NEW] |
| **Right about** | Needed for any enemy |
| **Stance** | Hostile, Wary, Neutral or Friendly |
| **Reaction** | One approach that works on them, one that backfires |

- **You can only reach** cards linked to one you already have. New links come from clues, favors and introductions.
- **Rank matters.** Someone 3 or more Status above you won't see you without an introduction.
- **Hit what a faction can't do without,** and someone linked to it reacts next turn. They feel the loss, whether or not they know it was you. [NEW]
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
- **Publish.** It's spent, for a head start in a contest: Rumor 1 SL, Fact 3, Proof 4. One a side in each contest. The rest can still be pressed. [NEW] The one it ruins becomes an Adversary.
- **File it.** A *proces verbal* is half a charge: more than talk, less than a trial (D 339). Only the head of a House can swear to one (§9). Your Fact counts 4 SLs instead of 3. But if you lose that contest, nothing you publish against them counts again. The Baron is counting on exactly that (D 213). [NEW]
- **Use it as a way in.** Lowers security one step, if it fits the place.

### Two accounts [NEW]

When something in the past matters, two people tell it differently. Each has a reason to.

- Each version is a **Rumor**. Which one you repeat, and to whom, is your choice.
- What really happened is in the sealed file before either of them speaks. A Fact or Proof settles it.
- Two versions, no more. Only for events a goal or a card hangs on.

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

- **Say the stakes first:** what a win, a costly win and a loss each mean. [TBE p.259]
- Take turns. SLs build your case or cut theirs. No count drops below 0. First to 15 wins.
- If the judge leans one way, that side starts with 1-4 SLs.
- **How well you won** is your count minus theirs:

| Lead | Result [TBE] |
|---|---|
| 1-5 | You win, and it costs you or you settle for less |
| 6-9 | You win |
| 10+ | You win, and something more |

- **A critical failure** halves that side's count, rounding up. It does the same in an audience. [TBE p.22, 252]
- **Changing approach binds the whole side,** whoever speaks. After a failure, or two uses in a row, use another skill. If you don't, the roll fails and still counts. [TBE p.256]
- **Walk out,** and they win with something more. A settlement both accept isn't walking out. [NEW]
- **Status** [NEW]: lose in public, lose 1. Beat someone of higher Status in public, gain 1.

**What moves the listener**
- **Reaction** [TBE p.258]: the approach they like gives +2 SL on a success. The one that backfires gives -2 SL, success or not. The worst kind just fails.
- **Reading them** [TBE p.257]: one Insight roll earns 1 leverage per SL, once. In a hearing, it uses your side's turn.

### Hearing: a contest with witnesses [TBE, the Trial p.264]

Everyone gets their say, so nobody wins at 15. Three rules are [NEW], from the fifth test: equal turns, the judge's liking once, and answering.

0. **Who judges?** Between Great Houses, the last word is the Landsraad's High Council (D 336). Below that, both sides must accept the judge and the ground. The GM names three judges, with what each is known for. Each side strikes one. [*Children of Dune*, the striking is NEW]
1. **Before.** The GM says the stakes, then seals three things: the judge's lean (0-4), one Reaction each way, and a skill for every speaker.
2. **Openings.** The accuser, then you. These SLs go to your own count.
3. **Their case.** One roll for each witness, with the witness's own skill, to build or cut. Then the accuser speaks until both sides will have had as many turns. [NEW]
4. **Your case.** The same for your witnesses. Then you, once.
5. **Closings.** One roll each.
6. **Verdict.** Read the lead in the first table under Contest. If it's a tie, one more roll each.

- **What the judge likes** gives its +2 SL once a side. What they dislike bites every time. [NEW]
- **Answering** [NEW]: cut their count and you get +1 SL. Nothing drops below 0, so answer someone who has built something, and build when they haven't.
- **Something more,** on a lead of 10+. Pick one: an enemy withdraws, someone in the room becomes a new card at Friendly, or the judge says a thing that binds others too. [NEW]

| Your chance to win, with two witnesses to their one | Challenging, 65 | Hard, 80 |
|---|---|---|
| Social 70 with Ex2, +20 on each roll | 85% | 67% |
| Social 60, +10 on each roll | 63% | 40% |
| The first of those, by the rules in the fifth test | 98% | 96% |

From `sim/hearing.py`, 8,000 hearings a cell. It leaves out the same-skill rule, leverage and published secrets.

Solo, the GM keeps both counts and rolls the other side with `--sealed`. The room tells you who's ahead. For a judge who's hard to read, add D10 to each side at the end. [TBE option]

### Their skills [TBE p.437-438]

Write these down before anyone rolls.

| Opponent | Main field | One other field | The rest | Ferocity |
|---|---|---|---|---|
| Easy | 35 | 35 | 35 | 1 |
| Medium | 50 | 40 | 35 | 2 |
| Challenging | 65 | 55 | 35 | 3 |
| Hard | 80 | 70 | 50 | 4 |
| Severe | 95 | 85 | 65 | 5 |
| Extreme | 100+ | 90+ | 70+ | 6 |

Fields are fighting, adventuring, social and lore. A duelist's tongue is not their main field.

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

- **Say the stakes twice** [NEW]: in plain words when the first trace appears, and again before the offer. What do they want, what happens to you if they get it, and what do they have right?
- Each step says **what they do** and **what trace it leaves**. The trace is a free clue.
- **Stopped if:** two things that would end the plan for good. You must be able to find out about both. They're sealed with the plan, and they never change.
- **Marked step:** mark at least one step that ends an act when it lands (solo loop, §2).
- The last step is what happens if you don't stop them.
- **Right about:** one line you couldn't honestly argue with. It stays true at the end, whoever wins.

**When it moves**
- At the end of each intrigue turn, roll D10. Equal to or under the turns since the last step, and the plan advances. That's about every 3 or 4 turns.
- It also advances at once when you're caught, or lose a public contest to them.

**How you push back**
- Knock out what a step needs, and they have to go around it. Rewrite the next step.
- **Do one of the two things under Stopped if,** and the plan is over. The GM says so, and the enemy has to live with it.
- **Before the last step, they make you an offer.** It should be worth taking.
- **Build the offer in three layers** [NEW]: what it does to the danger outside, which ally it hurts, and which of your traits or goals it goes against. If a layer is empty, the offer is too easy. The GM shows the first two. The third is yours to feel.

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
- **Kanly** [*Dune*]: a declared feud between Houses, under strict limits. The rules were made to protect bystanders (D 337). That's the law. In practice Houses bend it: Duke Leto has the families of dead agents turned out on forged papers, and his staff smile (D 59). It counts when someone proves it.
  - **Declare it** in writing, to the House and to the Landsraad. From then on, killing their agents on your ground is lawful.
  - **The Judge of the Change** watches. Only the High Council can overrule them, and only with the Emperor present.
  - **The duel:** the Houses agree terms first, below. Then each fighter asks whether the other is ready, in the old words.
  - **Cheating is expected.** Hidden needles, drugged blades. It counts only if someone proves it.
  - **The Judge can ban it.** Then nobody strikes until it's lifted (§9).
  - **Break the rules and get caught,** and your enemy starts the Landsraad contest with 4 SLs. [NEW]

**Terms of a duel** [NEW]. The seconds sit down with the Judge and settle five things. Whoever was challenged settles the first, then you take turns.

| Term | Choices |
|---|---|
| **Shields** | On or off |
| **Blades** | One, or one in each hand. Whose, and who inspects them |
| **The end** | First blood, yielding, or death |
| **Ground** | Where, when, and who watches |
| **The stake** | What the loser's House gives |

- **Settle any open term you like** when it's your turn. The other side hears it, and can fight it.
- **Overturn one term each:** spend 1 leverage, or win one opposed Protocol roll. Then you settle that term instead.
- **What you ask for shows.** Refuse shields, and they'll wonder what's on your blade.
- **Walk away from the table** after declaring kanly, and it counts as refusing the duel.

**What the shield term does.** Kindjals, holding 3 Resolve back. From `sim/duel.py`:

| You v them | Shields on: you win | Off: you win | Rounds, on / off |
|---|---|---|---|
| 30 v 50 | 20% | 46% | 14 / 7 |
| 50 v 50 | 79% | 82% | 7 / 4 |
| 70 v 80 | 61% | 62% | 5 / 4 |

Shields protect a trained fighter from an untrained one. Between good fighters, they only buy time.

**Habit.** Someone trained behind a shield defends well without one, and strikes too slowly (D 197). With shields off, a House-trained fighter has -10 to attack until they've wounded someone. Fremen, gladiators and smugglers don't. The table leaves this out, and between two House fighters it mostly evens out. [NEW, untested]

The numbers leave out poison, which wants a bare arm.

- **Poison** is an infiltration. Reaching the goal delivers it. The snooper is part of the security.
  - **Without a declared feud,** killing a member of a Great House by treachery breaks the Convention (D 334). If it's proved, they start the Landsraad contest with 4 SLs. [NEW number]

## 7. Dune in the room [NEW]

- **Truthsayer:** they always know whether you believe what you're saying. No roll, no drug. [*Dune*, *Chapterhouse*]
  - **It has limits.** They know that you're lying, and not what the truth is. If you believe something false, it reads as true.
  - **In the truthtrance,** which takes a dangerous drug, they also know which part was the lie. It's for hearings and high councils. [NEW split]
  - **True words can still mislead:** Protocol or Wit at -20.
  - **Sending someone who believes it** is the old way around one. It costs you that person's trust when they find out.
  - **Not knowing** works too. Have it done, and tell them not to tell you how. Then "I don't know where she is" is true. [*Children of Dune*]
  - **Verite** is a drug that makes it impossible to lie (D 343). Endurance DoS vs 10, 300 coin, lasts a scene. The Truthsayer isn't needed, and the law doesn't like it. [NEW numbers]
  - **The Sisterhood can teach a way past it.** Nobody else can. [*Chapterhouse*]
- **Voice:** resolves at once, outside the count. The audience ends, and when they realize, the GM reads their *Reaction*. Most turn Hostile. Hawat went away impressed (D 103). That matches TBE on mind magic (p.259).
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

## 9. The old law

From the *Dune Encyclopedia* (E, printed page), which isn't Herbert's. The numbers are [NEW] and unplayed.

### In force

**The accuser's trap** (E 577-578). It explains why the Baron goes pale at two words (D 213).

1. **You need** a Fact about someone. Without one, you don't know what to ask.
2. **Spend your move.** A paper turns up accusing *you* of treason, unsigned. You call them as your witness. The court sits at your next turn.
3. **They choose.** The GM settles which, sealed, before you hear.
   - **They refuse:** prison for contempt, until they talk. The enemy's plan has to go on without them.
   - **They talk:** you ask one question, with a Truthsayer listening. They can't lie, but they can answer narrowly. If the answer bears out your Fact, it becomes Proof.
4. **The price:** your case is never closed. It's a Fact about you, held by the court, and anyone who gets hold of it can press it.

- **Once for each person.** After that they have an answer ready.
- **It works on you too.** An enemy who holds a Fact about you can do the same. You choose: prison, or one question from the GM.

**Filing properly** (E 458). *File it*, in §2, takes the head of a House, under oath, before a Truthsayer.

- **If that isn't you,** win your lord over first: one roll if they're Friendly, otherwise an audience. The request costs them something, so expect a price.
- **They have to believe it.** The Truthsayer hears whether they do. If you've lied to your lord, they swear to it in good faith, and *Lies you've told* begins.
- **If the contest is lost,** your lord's stance drops one step, on top of what §2 says. They swore. You didn't.

The book describes both the oath and the unsigned paper. My reading: the oath is the law, and the trap is what lawyers made of it centuries later.

**The Judge's Ban** (E 489). Once kanly is declared, the Judge can freeze it.

- **Asking for one** is an audience with the Judge, who starts Neutral. Either side can ask. The Emperor or the High Council can also order it.
- **While it lasts,** no killing and no duel, by either House. A step of the enemy's plan that needs open violence has to go another way. What nobody can prove still happens.
- **Whoever strikes and is caught** is charged with treason. That's a hearing before the High Council, the other side starts with 4 SLs, and the stake is the House and everything it holds.
- **It ends** when the act ends, or when the Judge is persuaded to lift it.

### Optional, not in force

**War of Assassins** (E 63, 371, 684). The other lawful way to fight, for Houses that want gain more than blood.
- **Declare it** to the Emperor's court, the Guild and the Landsraad. A Judge is named.
- **Agree the number** of killers, the same for each side, and a list of who may be killed. Nobody else.
- **Each killer is one infiltration** against a name on the list.
- **It ends** when one House gives up everything but its lives, or has none left.
- **Kanly is personal.** This isn't. One lord meets another in kanly. Here, neither has to leave the table.

**Kanly in the old form** (E 488). Knives, no shields, to the death. Both sides use set words. The winner gets a small share, and the crown takes most of the rest.
- Your rule is that the Houses agree terms, and it stands. With this, a side can demand the old form instead of bargaining, and refusing it costs 1 Status.

**Counting votes** (E 373-374, 430). The Landsraad has 1,000: the Emperor 100, the Great Houses 400, the lesser ones 400, the Guild 100.
- **A Great House** has one to ten. Say Influence divided by 10, rounded down, at least 1. Lesser Houses vote in forty blocs.
- **The Guild publishes the count** before each session. It's said to take gifts.
- **To rise to a Great House:** three sponsors, and a majority of all 1,000 at three sessions running. That's a whole campaign's goal.

## 10. Open

1. **How hard should the plan push?** Dropping the D10 to a D8 makes it move faster.
