# Witcher case loop: draft v0.1

One case, from the client to the purse. You play the witcher. The AI runs the world, and the dice settle the rest.

**Tags:** [settled] you chose it. [TBE] is the core book, PDF pages. [Dune] comes from the tested Dune drafts. Everything else is new, unplayed and tunable. The numbers come from `sim/witcher_case.py`.

**The rules underneath,** audiences, infiltration, lies, fights and saves, are in `WITCHER_RULES_REFERENCE.md`.

## 1. The sealed case

The GM writes this before the first scene and never changes it. You don't open it until the case is over.

1. **What happened,** in order, each step because of the one before.
2. **What did it,** and why here and why now. Or that nothing did.
3. **What it wants.** One line.
4. **What the client left out.**
5. **Who gains** if it's never solved.
6. **Three things to learn:** what it is, why now, what the client hid. **Three separate ways** to learn each.
7. **The suspects,** three to five, and the fact that rules each one out. One is human. One can be "nothing did it."
8. **The five details,** one for each approach (§6). At least three have an answer.
9. **What happens next** if nobody stops it. Four steps, each leaving a trace.
10. **What the guilty party is right about.** It stays true at the end.
11. **The comfortable lie:** the story everyone would rather hear, and who pays for it later. If it would hold for good, write that.

**A fairness check before play:** take the wrong suspects one at a time. Can each be ruled out by something you could find? If not, fix the file.

## 2. A day

1. **One move** (§3).
2. **One night** (§4).
3. **The clock:** the GM rolls a D8, sealed. Equal to or under the days since the case last moved, and the next step happens. You see its trace, never the plan.

| Days until the hunt | Steps landed | Chance all four have |
|---|---|---|
| 4 | 1.0 | 0% |
| 6 | 1.6 | 1% |
| 8 | 2.2 | 6% |
| 10 | 2.8 | 21% |

So a week costs you about two. Somebody usually dies of it.

## 3. Moves

| Move | How it works |
|---|---|
| **Walk a scene** | The core clue is free if you look in the right place [TBE p.427]. Then up to three rolls, each on something you point at. Every 3 SL is one more clue |
| **Question someone** | An audience [Dune]. A friend needs one roll |
| **Go where you shouldn't** | An infiltration [Dune]. First time noticed, you're suspected. Second time, caught |
| **Ask the keeper** | See §5 |
| **Prepare by day** | One roll, no Fatigue (§6) |
| **Lie low** | 5 Resolve back [Dune] |

- **Extra clues from a scene,** three rolls: 0.6 at skill 40, 1.5 at 60, 2.9 at 80.
- **A failed roll costs you something other than the clue:** time, a witness, or somebody noticing.
- **What a friend would tell you anyway is free.**

## 4. The night

The night can buy you time. You pay in Fatigue, and each one blocks a box of Resolve until you sleep it off.

| Night | You get | Fatigue |
|---|---|---|
| **Sleep** | 3 Fatigue off, somewhere safe [TBE p.186] | None |
| **Late** | One preparation roll, then sleep | 1, after the sleep |
| **All night** | Two preparation rolls, **or a whole extra move** | 2, and nothing clears |

- **The extra move doesn't move the clock.** That's the reason to do it.
- **Some things only happen at night.** Watching a pond takes all of it.
- **Too tired:** once Fatigue and spent Resolve fill the track, more Fatigue becomes a wound [TBE p.194].
- **When Fatigue fills half the track,** an old injury wakes. The GM may use it once a scene, for -10.

## 5. Suspects, the codex and the keeper

### The board
Keep a list of suspects in the open. The first three to five come from what the witnesses say.

- **You strike them off, and say why.** The GM doesn't confirm it.
- **The GM never says the name.** If you ask "is it a...?", you get the facts again.
- **Two kinds of lore.** Witnesses give you what people say. Your training gives you what witchers know. The gap is a clue.

### Your codex
A real document you read, in the witchers' own words: `WITCHER_CODEX.md`. [suggestion, from your question]

- **You start with six pages:** the common things any witcher learns first.
- **Each page has five lines:** what people say, what's true, signs, what it can't stand, what it wants.
- **Every page is honest about its gaps.** Some lines are blank. Some are in another hand.
- **A few are wrong.** The GM knows which. When play proves it, you correct the page yourself, and it stays corrected.
- **You can't look up the answer.** At least two suspects fit any page's signs. What decides it is in the case.
- **It grows:** a page from the keeper, or one you write after a kill.

### The keeper [settled: he has the bestiary, he's for when a case stalls, he's unhappy about it and won't admit it]
Asking takes your move. Bring what you've found. You get **one** of these, and he picks:

- **A page** to copy into your codex.
- **A test** that tells two suspects apart.
- **What the common story gets wrong.**

He never names it. He says which lines he doubts. Then he puts it on your tab. While you owe him two, he wants an errand first.

## 6. The hunt

1. **Commit.** Say what it is and what it wants. The GM writes it down, and says nothing.
2. **Choose an approach.** Each needs its detail from the case.

| Approach | You must know |
|---|---|
| **Ambush** | Where it passes |
| **Bait** | What it can't resist. If that's a person, did you tell them? |
| **Lair** | Another way in |
| **Rite** | The true version of what was done |
| **Parley** | What it's owed |

3. **Prepare.** One success gives 1 Favor, plus 1 per 2 SL [TBE p.172]. One roll for each kind:

| Kind | If your theory is wrong |
|---|---|
| **The ground:** exits, light, a narrow door | Still works |
| **Its habits:** when, how, how far | Doesn't |
| **A ward:** a circle, a threshold | Doesn't |
| **A brew:** an oil or a potion | Doesn't. A potion also costs 1 Fatigue the morning after, right or wrong |

4. **The opening roll.** The skill that fits the approach, with up to 3 Favor. What's left of the pool carries into the scene.

| Roll | How it opens |
|---|---|
| **5+ SL** | On your terms. You choose where. If it's a fight, you get TBE's surprise round |
| **1-4 SL** | Even. You're where you meant to be. If it's a fight, roll initiative |
| **Failure** | On its terms. It knows you're there. If it's a fight, roll initiative. It never gets a free attack |

| Useful preparation rolls | Your terms | Even | Its terms |
|---|---|---|---|
| None, or all of them wrong | 14% | 46% | 40% |
| One | 27% | 46% | 27% |
| Two | 34% | 46% | 19% |
| Four | 41% | 46% | 12% |

Skill 60 for both. The Favor that doesn't work is the first you hear of being wrong.

5. **Flashbacks.** Small things only [settled]. Two a hunt, 1 Fatigue each, or 2 if someone helped [both my suggestions]. The full rule is in `WITCHER_DECISIONS.md`.
6. **If you're wrong,** say what you see now, and choose: get out, improvise, or talk. Getting out ends the hunt, moves the clock one step, and strikes off your theory.

**Hunting without a name** is allowed. You can only prepare the ground.

The fight itself isn't written. Until it is, use TBE's combat, one step at a time.

## 7. The end

The case isn't over when it's dead. There are three questions, in this order.

**What do you do about it?** Kill it, lift it, let it go, name the person behind it. At least two must hold up.

**What do you tell them?** This is where the armature is tested.

| | Now | Later |
|---|---|---|
| **The truth** | Somebody is ruined, or a crowd picks a culprit. The Church hears | It's done. Nobody can use it against you |
| **The comfortable lie** | Quiet, and usually the full fee | It goes on the list below |
| **Nothing** | No fee, or half | They guess. The clock's last step may still land |

**Lies you've told** [Dune]. Write down each one, who believes it, and what would prove it false. It starts as a rumor. It becomes a fact, then proof, as people who'd care get closer to the evidence.

**It isn't rigged.** Some lies hold, and the file says so before you choose. If every lie blew up, you'd only be learning the GM's opinion.

**What do they pay?** Payment is a scene. They look for a reason to pay less. Bring proof, or expect half. If the receipt says more than you got, you decide whether to sign it.

**Then,** Resolve is full again if an act ended. Write or correct a codex page. Ask who comes back.

## 8. For the GM

```
- Write the sealed case first. Run the fairness check. Never change it.
- Report. Never conclude. Never name the creature, and never confirm a strike.
- Before each roll: the skill, the player's modifier, and what could go wrong.
- Give the core clue without a roll when the player looks in the right place.
- Every evening, roll the D8 with --sealed. If it moves, show the trace.
- When the player commits, write it down word for word. Don't react.
- When preparation doesn't work, say so when it's spent. Describe. Don't explain.
- Never call the client a liar. Let the dates disagree.
- Offer the comfortable lie through a person who needs it, and let them argue well.
- Follow WITCHER_VOICE_DRAFT.md.
```

## 9. Tunable

| Knob | Now | Try |
|---|---|---|
| Clock die | D8 | D6 for a hunter who kills often, D10 for a slow curse |
| Steps in a case | 4 | 6 for a long one |
| Codex at the start | 6 pages | 10 if naming feels like guessing |
| Fatigue for all night | 2 | 3 if you never sleep |
| Preparation kinds | 4 | 3 if every hunt opens your way |

## 10. Open

1. **Plague in Novigrad:** inside, at the gates, or denied?
2. **Who runs security in 1269?** The novels leave the post in odd hands (SD 119-121).
3. **Signs:** paid in Resolve or in Fatigue?
4. **Does the keeper have a name yet?** Yours to give, or mine to offer.

## 11. The first test

A throwaway witcher and one short case. It answers four questions:

1. Was naming it fun, and did the answer feel fair?
2. Did you ever choose to stay up all night, and was it hard to choose?
3. Did you use the codex, or did it get in the way?
4. Did telling them the truth, or not, take you any time to decide?
