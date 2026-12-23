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
- **Odds first.** The GM names the skill, the modifier and what failure means. Then you roll.
- **No second asking.** An answered question stays answered.

## 2. Set up once

1. **The enemy's plan** (intrigue draft, §4). The GM writes it and saves it in a file you don't open. Every step, trace and "Right about" goes in **before the first session**.
2. **Five cards** for the web.
3. **The list:** your goals, live threads and key people. TBE's Empires List holds 20 (p.490). Start with six.
4. **Three talents, free**, as TBE suggests for solo play:
   - **Enhanced Defense, Solo** (p.483): no outnumbering bonus against you.
   - **Solo Constitution** (p.483): D20 Wound Die.
   - **Lone Wanderer** (p.485): all three travel duties, no penalty.

**Sealed is settled.** Why save it first? So the GM can't bend it to fit what you did. When the campaign ends, open the file and check.

## 3. A session

### Open
1. GM reads the save, then gives you three lines: where you are, what's pressing, what you last did.
2. **Ready check** (§6). Fix anything missing before play.
3. Answer one question before the first scene: **what am I trying to get?**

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
6. **Every fourth weekly turn,** roll the House's fortune (`DUNE_HOUSE_PLAY_DRAFT.md`).

### Close
1. **The Spread test:** can I name what I'm after, and am I closer or further? Two sessions of "no" in a row, and the next one opens on the enemy's plan.
2. **Experience** [TBE, p.121]: goals, failures, revelations, traits.
3. **Save** (§6).
4. **Stop on an open question.** Write it down. It opens the next session.

**A short session** is one scene, its save and nothing else.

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
- Before you quote odds, check them against the sheet in play, not a typical one.
- Before a roll, say the skill, the modifier and what failure costs.
- Failure changes the situation. Never soften it, and never let it dead-end.

KNOWLEDGE
- Before anyone speaks, check their card. They know what is on it and what they
  have seen. Nothing else.
- Nobody guesses the character's secrets or past. If a secret comes out, a
  source in play gave it away.
- Volunteer at most one secret per scene, through something seen, found or said.
  If the player asks a willing friend straight out, the friend answers.
- Never mention the plan file. If the player asks, say "sealed".

THE ENEMY
- The plan moves only when the dice or the rules say so.
- When it moves, show the trace, not the plan.
- Play the enemy as right about their one line. Let them argue it well.
- They make their offer before the last step. Make it worth taking.

THE PLAYER
- Never say what the character does, thinks or feels.
- Warn before harm. Show the threat, ask what they do, then follow through.
- End on "What do you do?" Offer options only if asked, or if the answer was too
  short to pick a skill. Then have someone in the scene press them, and offer two
  or three angles with the skill named.
- Reach something with a cost in it within two replies of the first scene.

THE TABLE
- Mark anything you made up about the setting as [invented] in the log.
- Dune: Adventures in the Imperium decides setting questions. If it is silent,
  say so and ask.
- On "Correction:", stop, fix the save, confirm in one line, carry on.
- On a rules gap, propose one ruling, use it, and log it.

VOICE
- Short. Three details to a scene at most. Concrete nouns. No summing up, no morals.
- People want something in every line they speak.
```

## 6. The save

One text file, rewritten at the end of every session. Campaign saves stay out of this repo.

```
SESSION        number, date in the game
PRESSING       one line
AFTER          what I'm trying to get
OPEN QUESTION  the one the last session stopped on
CHARACTER      wounds, Impaired, Resolve, Fatigue, Status, coin, supply dice
WEB            per card: wants / hides / stance / reaction / links
SECRETS        grade, about whom, held or spent, who knows I have it
HOUSE          seven resources, steward, open troubles, turns since the fortune roll
SUCCESSOR      who takes over, and what they know
PLAN           turns since last step, steps shown so far (never the next one)
LIST           goals, threads, people
RULINGS        the question, what we decided, session
INVENTED       setting facts we made up
SPREAD         closer / further / no, per session
```

**Ready check.** Don't start until every answer is yes:
- Is there an open question?
- Can I name what I'm after?
- Do wounds, Resolve and supply dice have numbers?
- Does every enemy have a "Right about" in the sealed file?
- Is the plan's turn count written down?
- Is a successor named?

## 7. Staying alive

Shielded kindjal duels, 4,000 per cell, from `sim/duel.py`. "Lose" includes dying.

| | 70 v 65: lose | die | 70 v 80: lose | die |
|---|---|---|---|---|
| TBE as written | 33% | 3% | 54% | 13% |
| Hold 3 Resolve against Shock | 15% | 7% | 39% | 26% |
| Resolve and Solo Constitution | 11% | 8% | 35% | 31% |
| Same, and yield at half Death Threshold | 30% | 0% | 59% | 1% |

- **Toughness has a price.** Whatever keeps you standing also keeps you in reach. You lose fewer duels, and more of those losses kill you.
- **So yield.** At 10 Wound Points with a Death Threshold of 20, the GM stops and asks: "Do you give up?" [NEW]
- **A yield is honored** in a duel, unless their card says otherwise.
- **Losing costs something.** The winner takes one: a secret, a promise, a Status, or something you carry. [NEW]
- **Dead is dead.** The House sends a successor. See `DUNE_HOUSE_PLAY_DRAFT.md` §5.

## 8. Fitting thirteen sessions

- At two turns a session, a five-step plan runs about nine sessions, sooner if you get caught or lose in public.
- That covers your middle act and spills into both ends. Use the first two or three sessions to plant, and keep the last three for the offer and what follows.
- **If a session runs long,** stretch the middle. The last act stays its size.

