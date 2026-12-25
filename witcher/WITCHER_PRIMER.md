# The Witcher on TBE: primer

For a new session. It carries what the Dune game taught us and the pitch for this one. Nothing here is locked. Everything marked [NEW] is untested.

## 1. The pitch

**A medieval hard-boiled detective who happens to be a witcher.** You walk crime scenes. You work out what did it. You lean on contacts for what they know and what they can get you. Then someone has to be paid, killed, cured or let go.

**What makes it hard-boiled** [proposed]
- The client has left something out.
- The job you're hired for is the way into the real one.
- The monster is often the honest party.
- The truth is worth less than the fee, and costs more.
- Nobody in town wants you there once it's solved.

**Settled**
- The engine is The Broken Empires (TBE), solo, with an AI as GM.
- The loop above.
- You play a witcher of your own, not Geralt. School, age and history are still open.
- The video games are texture. The novels win. The games fill in where the books are silent, and every borrowed piece is tagged.
- Read the world first, write rules second.

**Open, for the player**
1. The year, which decides the war.
2. One city, or the road? A city makes contacts matter. The road gives more monsters. A home city with cases outside the walls gives some of both. [suggestion]
3. The armature: the story's point, as a statement. Ask for it after the reading, and never turn it into a question.

## 2. The case loop [NEW]

One turn is a day. One move a day.

| Move | Built on |
|---|---|
| **Walk a scene** | TBE investigation, p.268: every 3 SL is a clue. Core clues are free, p.423 |
| **Lean on a contact** | One roll if they're Friendly, otherwise an audience |
| **Question someone** | Audience, intrigue draft §3 |
| **Go where you shouldn't** | Infiltration, same section |
| **Prepare** | Oils, potions, bait, ground, a borrowed key |
| **Lie low** | Get back 5 Resolve |

At the end of each day, roll for the case to get worse, the way the enemy's plan moves in the intrigue draft, §4. Someone else dies, the trail is cleaned, or a mob picks its own culprit.

### The sealed case file
The GM writes this before the first scene, and never changes the answer.

1. **What happened,** in order, each step because of the one before.
2. **What did it,** and why here and why now.
3. **What the client left out.**
4. **Who gains if it's never solved.**
5. **Core clues:** for each thing the player must learn, three separate ways to learn it.
6. **What happens next** if nobody stops it. Four to six steps, each leaving a trace.
7. **What the guilty party is right about.** It stays true at the end.

TBE lets a solo player invent the answer from the clues. Don't, here. A detective story needs an answer that was there all along.

### Naming the monster
This is the heart of it, and it belongs to the player.

- **The GM reports, and never concludes.** "The ribs are bent outward." Never "so it was a..."
- **Skill buys more detail.** It doesn't buy the name.
- **Start with three to five suspects,** at least one of them human. A good clue strikes one off.
- **Two kinds of lore.** Most monsters in the Witcher RPG's bestiary (p.266 on) come with a commoner's superstition and a witcher's knowledge. Witnesses speak the first. Your training gives the second. The gap between them is a clue.
- **You commit.** Say what you think it is, then prepare for that. Right, and the oil, bait and ground all count. Wrong, and you find out in the dark.
- **Curses** (Witcher RPG p.230) are cases too. The question is who hated whom that much.

### Contacts
Each contact is a card with five lines:

| | |
|---|---|
| **Good for** | What they know, or what they can get |
| **Wants** | From you, this month |
| **Won't** | The line they don't cross |
| **Stance** | Hostile, Wary, Neutral, Friendly |
| **The tab** | Who owes whom |

- Start with four or five. One is a resource (a smith, a herbalist), one is the law, and one is someone you shouldn't know.
- **Every lean goes on the tab.** Lean while you owe, and their stance drops a step.
- **They get leaned on too.** Whoever you're hunting can find out who talks to you.

### The ending
Finding out is half of it. The last scene asks what you do about it, with the client watching the purse. At least two answers should hold up: kill it, lift it, let it go, name the person behind it, or take the money and say nothing. Payment is a scene.

## 3. What to take from Dune

| Take | From | Change |
|---|---|---|
| Session shape, goals, acts, saves, GM script | `handoff/DUNE_SOLO_LOOP_DRAFT.md` | Little |
| Audiences, secrets, infiltration, lies, the moving plan | `handoff/DUNE_INTRIGUE_DRAFT.md` | Drop §9's Dune laws |
| Wounds, infection, dying | `handoff/DUNE_SOLO_LOOP_DRAFT.md` §7 | Add potions and toxicity |
| Life path in terms | `handoff/DUNE_CHARGEN_DRAFT.md`, `sim/chargen.py` | New careers. A witcher's early terms are the training |
| Villages, courts, tags | `handoff/DUNE_HOMEWORLD_DRAFT.md` | Drop the homeworld itself |
| How the GM writes | `handoff/DUNE_VOICE_DRAFT.md` | Keep the method, replace the voice |
| Dice | `play/roll.py` | None |

- **Fights:** `play/duel_table.py` runs one person against another with Dune weapons. Monsters need their own version. The habit to keep is one step at a time, with the player choosing.
- **Back in from TBE:** magic, the bestiary (p.436 on), and the armor Dune left out. Signs should be few, small and quick. How they sit on TBE's magic is a design question, not yet looked at.
- **Leave behind:** shields, spice, the Guild, kanly, Houses as a resource game.
- **Don't edit the Dune drafts.** Copy what you need into `witcher/`. If a fix helps both games, say so and ask.

## 4. What the tests taught us

1. **Resolve that refills nightly makes you superhuman.** 14 at most at the start, back in full only when an act ends.
2. **A fight rolled to the end is a result, not a scene.** Stop at each choice.
3. **Fog.** The player sees their own roll and its modifiers. Everyone else's numbers come as words: a glance at the door, not "2 failures left".
4. **Say the stakes plainly before a big roll.** Fog covers numbers, never what's at risk.
5. **The player must have something to chase.** A session spent defending falls flat.
6. **Never settle a scene the player hasn't chosen to enter.** Put it to them, then stop on "What do you do?"
7. **One leverage for what moves someone** was the best-liked spend in play. Build it into questioning.
8. **An offer needs three layers:** what it fixes, whom it hurts, and which of your own traits it goes against.
9. **Traits and Expertise get forgotten.** Offer them out loud.
10. **The first drafts sounded like an English village.** Write the voice guide before the first scene. For this one: Slavic and Central European ground, dry humor, short sentences, and no imitation of Chandler. The genre lives in the plot.
11. **Reading the novels late meant rewriting rules.** Read them first.

## 5. Sources and reading

**Order of authority**
1. Sapkowski's stories and novels.
2. The Witcher TRPG. It follows the video games in places, so tag what comes from them.
3. The video games, as texture. Tag them **[game]**. They never overrule 1.
4. Our own, marked [invented].

**Read in this order:** the two story collections, then the saga, then the standalone novel, then the RPG. The stories are nearly all contracts, so they matter most here.

**What to look for**
- **How a case goes:** who hires, what they hide, how it's worked out, what it pays.
- **Each monster:** signs, habits, lies told about it, what it wants.
- **The trade:** rates, haggling, laws, who may refuse a witcher a bed.
- **Who has power in a town,** and who they answer to.
- **What the books contradict,** in themselves or in the RPG.
- **Voice:** how people talk, swear and avoid a subject.

**Notes:** one file, `witcher/WITCHER_CANON_CHECK.md`. Claim, source, page, and whether a rule depends on it. Own wording.

**Split the read** between parallel readers only if the player says so. It costs more, and it caught things a single pass missed on Dune.

## 6. House rules for the session

- **Book text never goes in the repo.** Own wording, numbers and page references only. The books stay out too.
- **Saves, sealed files and test characters stay out of the repo.**
- **The GM never shows or hints at the sealed file.** That includes chat about design. The sample adventure at the back of the Witcher TRPG counts as sealed: the player may want to run it.
- **Drafts are drafts.** Offer choices, name what's tunable, and wait.
- **Style:** short, plain, answer first. No em-dashes.
- **Never invent facts about the player's character.** Mark invention.

## 7. Order of work

1. The player answers §1's open questions, one at a time.
2. Read the books. Write the canon check.
3. Voice guide, two pages at most.
4. The case loop as a real draft: scene, suspects, contacts, the clock.
5. **One test case,** with a throwaway witcher, before anything else is written. If naming the monster isn't fun, fix that first.
6. Then chargen, signs, potions, monster fights, gear, travel.
7. Log each test, fix what broke, test again.

## 8. First message for the new session

Start the session on the repo `tbe-foundry`, branch `claude/inspiring-albattani-8gmaof`. **The main branch doesn't have this work.** Attach the novels, the Witcher TRPG and the TBE core book. Then paste:

```
Read witcher/WITCHER_PRIMER.md in full, then the solo loop and intrigue drafts it
points to in handoff/. We're building a solo Witcher game on The Broken Empires: a
medieval hard-boiled detective who happens to be a witcher. The books are attached and
stay out of the repo.

Tell me what you have and what's missing. Then ask me the open questions in section 1,
one at a time. Don't write any rules until you've read the books.
```
