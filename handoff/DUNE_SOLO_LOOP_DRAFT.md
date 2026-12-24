# Dune solo loop on TBE: draft v0.1

You play one character. An LLM runs the world. Dice settle what neither of you should.

**Tags:** [TBE] is ch.19, p.480-491. [NEW] is mine, tunable and unplayed. The GM rules draw on your pacing PDF and the GM advice file.

This is written without your solo kit in hand. Where the two disagree, the kit's save format should win.

## 1. Who decides what [NEW]

| You | The dice | The GM |
|---|---|---|
| What your character does, says, thinks and feels | Whether it works | What people want, and what they do next |
| When to yield or walk away | Yes or no, when nobody knows | What a result looks like |
| Facts about your past and your House | When the enemy's plan moves | What a trace looks like |

- **Real dice only.** The GM rolls with `play/roll.py`, which shows and logs every roll. It never makes up a number.
- **Your side is open, theirs is in fog.** The GM names the skill, your modifier and what could go wrong. It never gives a percentage, a target number, a running total or an enemy's skill. You get what your character can see. [NEW, from the tests]
- **No second asking.** An answered question stays answered.

## 2. Set up once

In this order:

1. **The House, its homeworld** (`DUNE_HOMEWORLD_DRAFT.md`), **then your character up to the crisis** (`DUNE_CHARGEN_DRAFT.md`).
2. **Three goals** (below).
3. **A successor.** Name one of the people you've met on the way.
4. **Five cards** for the web. You know what your character would know. What they hide goes in the sealed file.
5. **The enemy's plan** (intrigue draft, §4). The GM writes it in a file you don't open. Every step, trace, "Right about" and "Stopped if" goes in **before the first session**.
6. **The opening question.** The GM asks one, out of the crisis. Session 1 starts there.
7. **The list:** goals, live threads and key people. TBE's Empires List holds 20 (p.490). Start with six.
8. **Three talents, free**, as TBE suggests for solo play:
   - **Enhanced Defense, Solo** (p.483): no outnumbering bonus against you.
   - **Solo Constitution** (p.483): D20 Wound Die.
   - **Lone Wanderer** (p.485): all three travel duties, no penalty.

**Sealed is settled.** Why save it first? So the GM can't bend it to fit what you did. When the campaign ends, open the file and check.

### Goals [TBE, p.70-76]

Hold three, five at most.

> I will **[act]** to get past **[obstacle]**, so that I can **[want]**.
> **Done when:** ... **Lost if:** ...

- It must be yours to do, take at least a session, and be able to end. If one would finish another, merge them.
- **Start with** [NEW]: one against the crisis, which is the act's goal. One from a Life Event. One that has nothing to do with the enemy.
- **Rewrite goals** only at the close of a session.

### Acts [NEW]

An act ends when its goal is won, lost or given up, or when a marked step of the enemy's plan lands. The GM says so out loud. Its last scene has the same three layers as the enemy's offer (intrigue draft, §4). Then:

- Resolve is full again.
- Pick the next act's goal, and whether its turns are weeks or days.
- If the act ran on days, roll the House's fortune once.

Plan for three acts. [suggestion]

## 3. A session

### Open
1. GM reads the save, then gives you three lines: where you are, what's pressing, what you last did.
2. **Ready check** (§6). Fix anything missing before play.
3. Name the goal you're chasing. **What am I trying to get?**

### Play: one or two intrigue turns
Each turn is one move, run as one or two scenes.

1. **Say what you expect** the scene to be.
2. **Roll D100** for how it really starts [TBE, p.489]:

| D100 | |
|---|---|
| 1-50 | As expected |
| 51-63 | Something you expected is missing |
| 64-76 | Something extra. Roll two words (p.488). |
| 77-100 | Something else happens. Roll an event (p.487). |

3. **Play it.** Start late. Leave when the question is answered.
4. **Write what changed:** a secret, a link, a stance or a wound.
5. **Roll for the plan.** The GM moves it if it's due, and shows you the trace.
6. **Night** [TBE, p.182]: each open wound gets a Recovery roll on Endurance. An infected one gets a sepsis check instead. Seeing a doctor isn't a move. See §7. On weekly turns, make the rolls for seven nights, or call it healed if you lay low.
7. **Every fourth weekly turn,** roll the House's fortune (`DUNE_HOUSE_PLAY_DRAFT.md`).

### Close
1. **The Spread test:** can I name what I'm after, and am I closer or further? Two sessions of "no" in a row, and the next one opens on the enemy's plan.
2. **Experience** (below). Spend it now or at the start of the next session.
3. **Save** (§6).
4. **Stop on an open question.** Write it down. It opens the next session.

**A short session** is one scene, its save and nothing else.

### Resolve [NEW, replaces TBE p.182]

Resolve doesn't come back overnight. It comes back **in full when an act ends**, and **5 when you spend a move lying low**.

Spending 2 a roll over ten audiences in a row, with 14 Resolve (the most at creation) and one person after another who's Wary (`sim/resolve_pool.py`):

| | First audience | Second | Third | Tenth |
|---|---|---|---|---|
| TBE, 3 back each night | 94% | 90% | 83% | 80% |
| Once an act | 94% | 81% | 71% | 69% |

So by the second you're choosing.

**Fatigue** does clear with a night's rest [TBE p.182], by how safe the place is: 3 if safe, 2 if neutral, 1 if precarious, none if dangerous. Without food or water, none.

### Experience [TBE, p.121-124]

| Once a session | XP |
|---|---|
| You rolled against something in the way of a goal | 3 |
| You finished a goal | 1 each |
| You failed or gave up a goal, and it hurt | 1 |
| A revelation changed how your character sees things | 1 |
| You took a penalty from a trait, and it mattered | 1 |

**Traits.** When one of yours would make this harder, say so and take up to -20. The GM may point at the chance. You decide. A trait can also give you up to +20, but that pays nothing.

| Buy | Cost |
|---|---|
| Raise a skill | 1 XP a try. Roll over the skill for +1D4+1, otherwise +1. |
| Expertise | Ex2 4, then Ex3 6, then Ex4 8. The skill must be 40, 60 or 80. |
| A Talent | 5, unless it says otherwise. The Dune talents too, if you meet the entry. |
| A new language or lore specialty | 3, starts at 20 |

**Where it leads:** 3 to 6 XP a session is about 40 to 75 over thirteen sessions. That's one skill to Ex3, two or three Talents, and a weak skill made usable. At 70 a try mostly gives +1, so growth goes sideways.

## 4. Asking the oracle [TBE, p.486]

Ask a yes/no question that assumes trouble. "Is the room watched?" beats "Is it safe?"

| Odds | Hard yes | Yes | No | Hard no |
|---|---|---|---|---|
| Certain | 01-25 | 26-90 | 91-98 | 99-00 |
| Likely | 01-17 | 18-70 | 71-93 | 94-00 |
| 50/50 | 01-10 | 11-50 | 51-90 | 91-00 |
| Unlikely | 01-07 | 08-30 | 31-83 | 84-00 |
| Impossible | 01-02 | 03-10 | 11-75 | 76-00 |

- **Doubles** also bring an event.
- **Don't ask** what the plan file or a card already answers. The GM checks those first.
- **Three questions a scene**, at most. After that, decide. [NEW]
- **New person?** Roll four words (p.491). Everything about them comes from those words.

## 5. Rules for the GM

Paste this in as it stands.

```
You run a solo Dune game on The Broken Empires rules. The player runs one character.

DICE
- Never invent, assume or adjust a roll. Run play/roll.py and show its output.
- Skill rolls: roll.py check SKILL --mod N --favor N --why "..."
- Other dice: roll.py d10 --under N --why "..."
- The enemy's plan: add --sealed, then read the last line of sealed.log yourself.
  Tell the player only that the roll was made, and show the trace if it moves.
- Roll only when a table or a rule calls for it. No spare rolls.
- Each turn: ask what they expect, roll the D100 for how it starts, play the scene,
  write what changed, roll for the enemy's plan (--sealed), then the night.
- Before a contest or a hearing, say the stakes. Then seal the judge's lean, the
  Reactions and a skill for every speaker. Never pick a skill after seeing a roll.
- Before a roll, say the skill, the player's modifier and what could go wrong.
- Never say a percentage, a target, a running total, a Tolerance, how many safe
  rolls are left or an enemy's skill. Keep the count in the sealed file. Roll
  the Timer Die and the Suspicion Die with --sealed.
- Show it in the room instead: cooler, listening, leaning, won. Give one clear
  sign when patience starts to run out.
- If a move would end the scene or start a fight, show that danger in what
  people do. Don't label the choice.
- If a skill has Expertise, add --ex N.
- Play duels with play/duel_table.py, one step at a time. Stop for the player at
  every choice: speed, attack or taunt, which maneuver, how to defend, whether
  to stay up. Never roll ahead.
- Failure changes the situation. Never soften it, and never let it dead-end.

KNOWLEDGE
- Before anyone speaks, check their card. They know what is on it and what they
  have seen. Nothing else.
- Nobody guesses the character's secrets or past. If a secret comes out, a
  source in play gave it away.
- Volunteer at most one secret per scene, through something seen, found or said.
  If the player asks a willing friend straight out, the friend answers.
- Never mention the plan file. If the player asks, say "sealed".

THE STAKES
- When the enemy's plan first shows, say plainly what they want, what happens to the
  player if they get it, and what they have right. Say it again before their offer.

SPICE
- Follow DUNE_SPICE_DRAFT.md. When Hook goes up, roll the D10 sealed and say nothing.
- A vision is an image, two or three lines. True, and no explanation. It happens
  unless the player acts.

THE ENEMY
- The plan moves only when the dice or the rules say so.
- When it moves, show the trace, not the plan.
- Play the enemy as right about their one line. Let them argue it well.
- They make their offer before the last step. Make it worth taking, and have it
  cost the player an ally or something they believe. Name the ally, not the feeling.
- If the player does something under "Stopped if", the plan is over. Say so.

THE LAW
- Follow the intrigue draft, section 9. Only what is under "In force" applies.
- When the player springs the accuser's trap, decide sealed whether the witness
  refuses or talks, before you describe the court. A witness never lies to the
  Truthsayer. They may answer narrowly.
- An enemy may use the trap or ask for the Ban too, if they have what it needs.

THE PLAYER
- Never say what the character does, thinks or feels.
- Before each session, put something in the way of one of their goals, with two
  ways past it. Never write or finish a goal for them.
- Say it when an act ends.
- Warn before harm. Show the threat, ask what they do, then follow through.
- When a trait of theirs would bite, offer the penalty and its 1 XP. Once a session.
- End on "What do you do?" Offer options only if asked, or if the answer was too
  short to pick a skill. Then have someone in the scene press them, and offer two
  or three angles with the skill named.
- Reach something with a cost in it within two replies of the first scene.

THE TABLE
- Mark anything you made up about the setting as [invented] in the log.
- Frank Herbert's novels decide setting questions, then Dune: Adventures in the
  Imperium. If you recall a novel without the text, say so. If both are silent, ask.
- On "Correction:", stop, fix the save, confirm in one line, carry on.
- On a rules gap, propose one ruling, use it, and log it.

VOICE
- Short. Three details to a scene at most. Concrete nouns. No summing up, no morals.
- Follow DUNE_VOICE_DRAFT.md. If a scene could happen in a village on Earth, rewrite
  it. No weekdays, pets, weather talk or household props from our time.
- Show the form people follow, then who bends it. One strange word a paragraph.
- One custom a scene that nobody explains. Strange customs, plain words.
- People want something in every line they speak.
```

## 6. The save

Two text files, rewritten at the end of every session. Keep them somewhere lasting, never in a temporary folder. Campaign saves stay out of this repo.

**The open save** holds only what your character knows.

```
SESSION        number, date in the game, act, weeks or days
PRESSING       one line
AFTER          what I'm trying to get
OPEN QUESTION  the one the last session stopped on
GOALS          each with its Done when and Lost if
CHARACTER      skills, attributes, Ability Scores, Talents, gear
CONDITION      wounds with their RB, infection, Impaired, Resolve, Fatigue, Hook, weeks since a ration, Status, coin, supply dice, traits, Expertise, unspent XP
WEB            per card: wants / can't do without / stance / links. Hides and reaction only once found, else "ask"
SECRETS        grade, about whom, held or spent, who knows I have it
OWED           promises and debts, both ways
HOUSE          seven resources, steward, open troubles, turns since the fortune roll
SUCCESSOR      who takes over, and what they know
PLAN           turns since last step, traces shown so far
LIST           threads, people
RULINGS        the question, what we decided, session
INVENTED       setting facts we made up
SPREAD         closer / further / no, per session
SEALED FILE    where it is
```

**The sealed file** is the GM's. Don't open it.

```
PLAN           every step, its trace, which steps are marked
STOPPED IF     two things that end the plan
RIGHT ABOUT    one line per enemy
TRUTHS         what really happened, wherever two people tell it differently
CARDS          what each one hides, their reactions, their skills
COUNTS         Tolerance, running totals, dice rolled in fog, whether spice has taken hold
```

**Ready check.** Don't start until every answer is yes:
- Is there an open question?
- Do I have three goals, each with a Done when?
- Do I know which act this is, and whether turns are weeks or days?
- Are my skills, attributes and Talents in the save?
- Do wounds, Resolve and supply dice have numbers?
- Does the character have two or three traits?
- Does every enemy have a "Right about" and a "Stopped if" in the sealed file?
- Is the plan's turn count written down?
- Is a successor named?

## 7. Staying alive

### A duel at the table [NEW]

Every exchange is yours to answer. `play/duel_table.py` rolls one step, then stops.

1. **Speed.** You see who's faster. Spend Resolve 1 for 1 to go first.
2. **Your turn.** Attack, with up to 3 Resolve. Or taunt with Wit or Intimidate, to spoil their next roll.
3. **You're through.** Now pick a maneuver: the slow blade, off balance, another place, disarm, trip, or call on them to yield. A critical picks two.
4. **Their turn.** You see the attack coming and how good it is. Then choose: dodge or parry, and how much Resolve.
5. **You're going down.** 3 Resolve keeps you up. Or let it end here.

You can yield, talk or try something else between any two steps. You see their wounds in words. Before the first blow, the GM says how they look beside you: weaker, a match or better.

### Hurt places [TBE, p.173]

The duel script does this for you. The Wound Die decides which.

| Place | Odd | Even |
|---|---|---|
| Arm | You drop what it held | That, and the arm is useless. With the right arm gone, fight left-handed at -20 (p.167) |
| Leg | You fall | You can't run or charge |
| Head | You lose your next action | Shock |
| Body | Endurance or Shock | The same |

A place Impaired twice means Shock.

### Dying [TBE, p.174, 177]

You die at once when your lethal wounds go **over** your Death Threshold. Drop in Shock with wounds over your Lethality Level, and you're Dying.

1. **At the end of each round,** counting the one you fell in, roll the Wound Die + Toughness. You die if it's equal to or under the rounds so far. 3 Resolve cancels one such death.
2. **A natural 20** on your D20 stops it. [NEW. TBE only names the 10 on a D10.]
3. **Someone else can save you,** from the next round: a Heal roll takes 1 WP off one wound, +1 per 2 SL. At your Lethality Level or below, you stop Dying. You can't do it yourself.

**Who's there?** [NEW] In an agreed duel, each side brings a second, so name yours first. Anywhere else, whoever is in the scene. If that's nobody, you're alone with the die, and without Resolve it saves you about one time in four.

### Wounds afterwards [TBE, p.178-182]

| When | What | Result |
|---|---|---|
| **Within the hour, once per wound** | Heal roll | Success: -1 WP, and 1 more per 3 SL. RB 0, +10 per 3 SL. Failure: RB -10. Critical failure: RB -30 |
| **Nobody treats it** | | RB -20. It can't be treated later |
| **Each night** | Endurance + RB, and up to 20 either way for how clean the place is | Success: -1 WP, and 1 more per 3 SL. Critical failure: infected |
| **A doctor at your bedside** | Adds twice the tens digit of their Heal to that roll | |
| **Infected** | No recovery. Heal once a day to purge it | Each day, D20 + Toughness. Equal to or under the infected WP, and it turns septic |
| **Septic** | -30 to everything, two days to live. Heal at -10, once a day | Success: cured, Lethality Level -1 for good. After two failures, amputation at -20 or death |

RB is the wound's Recovery Bonus. It never changes once set.

### The odds, for tuning

Shielded kindjal duels, 4,000 per cell, from `sim/duel.py`. "Lose" includes the other two. "Dying" is before anyone helps.

| | 70 v 65: lose | die outright | left Dying | 70 v 80: lose | die outright | left Dying |
|---|---|---|---|---|---|---|
| TBE as written | 33% | 3% | 18% | 55% | 12% | 31% |
| Hold 3 Resolve against Shock | 16% | 6% | 9% | 39% | 25% | 14% |
| Resolve and Solo Constitution | 10% | 7% | 3% | 33% | 28% | 5% |
| Same, and yield at half Death Threshold | 30% | 0% | 2% | 58% | 0% | 2% |

- **Toughness has a price.** Whatever keeps you standing also keeps you in reach. You lose fewer duels, and more of those losses kill you.
- **So yield.** At 10 Wound Points with a Death Threshold of 20, the GM stops and asks: "Do you give up?" [NEW]
- **A yield is honored** in a duel, unless their card says otherwise.
- **Losing costs something.** The winner takes one: a secret, a promise, a Status, or something you carry. [NEW]
- **Dead is dead.** The House sends a successor. See `DUNE_HOUSE_PLAY_DRAFT.md` §5.

## 8. Fitting thirteen sessions

- At two turns a session, a five-step plan runs about nine sessions, sooner if you get caught or lose in public.
- That covers your middle act and spills into both ends. Use the first two or three sessions to plant, and keep the last three for the offer and what follows.
- **If a session runs long,** stretch the middle. The last act stays its size.

