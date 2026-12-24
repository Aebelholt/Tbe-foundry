# Spice: draft v0.1

One page. Spice shows you what's coming, and then you can't do without it. Every number is [NEW] unless a source is named.

**Sources:** *Dune* (D), *Dune Messiah* (M), *Heretics* (H), *God Emperor* (G), *Chapterhouse* (C), *Children of Dune* (CD), with PDF pages. *Sand and Dust* (SD) p.70-72. TBE's poison format, p.191-192. The novels win.

## 1. Three ways to take it

| | What it is | Price | Hook |
|---|---|---|---|
| **A trace** | Spiced coffee at a good table | You're a guest | None |
| **A ration** | A pinch every day, the noble habit | 25 coin a week | +1 a month |
| **A heavy dose** | Enough to see by | 200 coin | +1 each |

**Merchants and clerks** sprinkle a little on one meal a day (CD 200). That's how billions come to need it. It's too slow to count in a campaign.

**On Arrakis** the ration is free, because it's in everything you eat (D 68, 128). You can't refuse it. Hook goes up by 1 a month.

**The ration** gives +20 on Endurance against poison and infection. (D 68, for poison. Infection is [NEW].) It also gives a very long life, up to three times ours (SD 72).

## 2. A heavy dose: see what's coming

Take it before a scene or at the start of a turn. Ask one:

- **What does my enemy do next?** The GM reads you the next step of the sealed plan, as an image.
- **How does this scene go wrong?** The GM decides that first, writes it down, and then shows you.

Then:

- **It's true, and it happens unless you act.** If you do nothing, no roll stops it.
- **You get what you'd see and hear.** No names you don't know, no reasons, no odds.
- **One detail is wrong.** The GM picks which, writes it down, and tells you afterward. Paul sees Idaho beside him in the desert, and Idaho is dead by then (D 159). Looking changes what you see (D 193). [NEW]
- **The cost:** 2 Fatigue, and Hook. Until you've slept, -20 to Insight. You keep answering people before they've spoken.
- **Look twice and it sets.** If you ask about the same thing again, nothing you do can stop it. Prophets make their predictions come true (C 323). [NEW]
- **One vision a turn.** A second dose the same turn gives only the cost.

**You can't look into a fight,** or anywhere else that many quick choices meet. It's a blur (D 198).

Everyone with prescience is blind to someone. If the enemy has prescience or a Guild Steersman at their side, you see nothing, and that tells you something. [NEW, after D 314 and M 14-16]

## 3. The hook

Each time Hook goes up, the GM rolls a D10 in secret. **Equal to or under Hook, and you're hooked.** **Settled:** you aren't told, though it breaks our rule that you see your own side. You find out the first week you go without. Jessica's body knew before she did (D 129).

| Hook | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Hooked by now | 10% | 28% | 50% | 70% | 85% | 94% |

- **Coming down:** a clean month takes 1 off Hook, if it hasn't taken hold.
- **Hooked:** you have the trait *Spice Addicted*. You need the ration every week.
- **Hook 6 or more:** your eyes are blue, edge to edge. On Arrakis it's a rank. Fremen think nothing of it, but smugglers trust you less the bluer you are (D 270). Anywhere else, everyone knows what you are and what you need. Contact lenses hide it (H 30), 30 coin, and Perception beats them.

## 4. Without

Count the weeks since your last ration. A heavy dose counts as one. Each week, roll Endurance against a Body wound, less your SLs:

| | WP each week | How it ends |
|---|---|---|
| **Under fifty** | 1 times the weeks so far | Live through six weeks and it lets you go. Hook goes to 5. |
| **Fifty or older** | 2 times the weeks so far | It doesn't. You find spice or you die. |

- **These wounds** don't get infected, and they don't heal until you've had spice or it has let you go.
- **From week two,** no Resolve comes back.

**On Arrakis it never lets go.** If you were hooked there, both rows end the same way: you take spice with you, or you die. Paul says so at fifteen, and Jessica believes him (D 129). A ration off-world is a habit. Arrakis is a change. [NEW split, to fit *Dune* and *Chapterhouse* together]

**Why age matters:** the Sisterhood teaches that withdrawal can kill you if it comes in late middle age (C 217). Without spice, billions would die (M 8). Fifty is [NEW].

**The odds,** with 20 WP, from `sim/spice.py`. Fifty or older, you die in week five or six, whatever your Endurance. Under fifty:

| Lives through it | Unhurt | Carrying 6 WP of wounds |
|---|---|---|
| Endurance 30 | 88% | 1% |
| Endurance 50 | 98% | 37% |
| Endurance 70 | 100% | 81% |

So off Arrakis, you can break the habit while you're young and whole. It takes six turns, and you finish them badly hurt.

## 5. Who holds the supply

- **On a card,** "Can't do without: spice" is the strongest line there is. Cut the supply and you have 2 leverage on them a month. So does anyone who cuts yours.
- **As a gift,** a heavy dose is worth 1 leverage with one person, once. A second one is an insult, or an arrangement.
- **Your House can pay** your ration: lean on Wealth once every other month. The head of the House will know, and may ask what they're buying.
- **Hoarding is forbidden** (SD 70), and every House does it. Five heavy doses are private. Ten or more are a stockpile, a secret worth a **Proof** to whoever sees it.
- **If the House falls,** the hoard is what you bargain with (SD 70).

**Is the price right?** The highest price on record in *Dune* is 620,000 solaris for ten grams (D 338). At two grams a heavy dose, 200 coin makes a coin worth about 620 solaris, at the peak. In a normal year it's worth less. Good enough for a price list.

**This card is for the time before *Dune*.** Later, one man doles it out, and later still it's cheap. See `DUNE_ERA_DRAFT.md`.

## 6. Left out

- **Spice essence and the Water of Life.** Untrained, they kill you. Once a Reverend Mother has changed the Water, a whole sietch can share it (D 234). For a Bene Gesserit, that's a whole story, not a dose.
- **Navigators.** They live in the gas. They're people to deal with, not something to become.

## Tunable

- **-20 to Insight** is there so visions and reading people don't stack. -10 is gentler.
- **Two weeks' grace** before the wounds start, if withdrawal comes on too hard.
- **Six weeks, and fifty years,** are both guesses. Longer or younger makes it harder to quit.
