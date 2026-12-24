# Dune travel on TBE: draft v0.1

Any world. Arrakis is one of them.

**Tags:** [TBE] is ch.12, p.196-233. [DC] is the Dune core: worlds p.75-83, the Guild p.49-50. [NEW] is mine, tunable and unplayed. Odds come from `sim/travel.py`.

## 1. Three scales

| You're going | Use | Time |
|---|---|---|
| **Between worlds** | Passage, §2 | One intrigue turn |
| **Across a world**, by a known way | Nothing. You arrive. | Hours or days |
| **Across a world**, through the wild | TBE Journey, §4 | Days a leg |
| **Over ground that hunts you** | Crossing, §5 | One scene |

**Roll only when getting there could cost you something you need.**

## 2. Between worlds

Only the Guild crosses between stars. Folding space takes no time. Waiting for the ship to fill does. [DC]

| Passage [NEW] | Price | |
|---|---|---|
| Steerage | 50 | Crowded. Everyone sees you. |
| Cabin | 200 | A door that locks |
| In a House's ship | A favor | You arrive as their guest, and look like it |
| Unlisted | 400, or a Fact | The Guild knows. Nobody else does. |

**On board** [DC]
- **The Guild knows** who you are, what you carry and where you're going. It may sell that.
- **You stay in your own ship.** No calls out, no sensors.
- **Nobody fights.** Your enemy may be parked beside you. Break the truce and you lose passage, and perhaps your House does too.

**What it costs you** [NEW]
- The trip is your move for that turn. If your act ran on days, it runs on weeks from now on. Roll for the enemy's plan as usual.
- An audience on board works only with people in the same ship as you. Nobody crosses the hold (D 30-31). To talk to anyone else, catch them in port.
- The passage from mustering out covers one cabin, one way.

## 3. Arriving on a world [NEW]

Fill in a card. It joins the web as a place.

| On the card | |
|---|---|
| **Rules it** | Who, and what they want from visitors |
| **Forbids** | What gets you arrested, or worse |
| **Hunts** | What the wild does to you |
| **Wants from off-world** | What you can trade on |
| **Way in** | One person who will talk to you |

- **You start with one link:** the way in. Your other cards are a world away.
- **You're a stranger.** Your Status counts one lower, unless your House's name means something here.
- **On your homeworld** you start with two links: someone who's glad to see you, and someone who remembers why you left. Your Status counts in full.
- **Customs:** clean papers, no roll. Something to hide makes it an infiltration, Guarded at the main port and Lax at a smuggler's strip.

### Eleven worlds

Rulers and settings are from DC, in my words. *Hunts* and *Forbids* are [NEW], drawn from its descriptions.

| World | What it is | Rules it | Hunts | Forbids |
|---|---|---|---|---|
| **Arrakis** | Desert, spice | Harkonnen, for the Emperor and CHOAM | Worms, storms, thirst | Spice you can't account for |
| **Caladan** | Ocean, farms, vineyards | Atreides | Open sea and weather | Little. People talk to the Duke's men. |
| **Giedi Prime** | Industry over a ruined world | Harkonnen | Patrols, slavers, bad air | Being off your permitted route |
| **Ix** | Cities underground, machines | Vernius | Sealed doors, watching machines | Asking what a machine does |
| **Junction** | Landing fields, the Guild's seat | Spacing Guild | Guild security | Any violence at all |
| **Kaitain** | The Imperial capital | Corrino | Bureaucrats and informers | Disrespect, in public |
| **Poritrin** | Rivers and farmland | Maros | River and floodplain | Meddling with the trade in people |
| **Richese** | Cities, fine devices | Richese | Falling debris from a dead moon | Copying their work |
| **Salusa Secundus** | Prison world, irradiated | Corrino | Beasts, weather, the ground itself | Being there |
| **Tleilax** | Closed, devout, biotech | The Tleilaxu | The people | The holy city, to all outsiders |
| **Wallach IX** | Bene Gesserit school | The Sisterhood | Being read | Nothing. They simply know. |

**A homeworld can be any of these,** or one you make up. Then it's your canon. `DUNE_HOMEWORLD_DRAFT.md` rolls one up, and you write its card.

## 4. Journeys [TBE, p.198-216]

Follow the book: Track to move, Survival for Fatigue, Perception for the Event. Hexes are 10 miles. Three things change.

- **Alone:** use Lone Wanderer, and +5 on the Fatigue table (p.205).
- **Harsh worlds** [NEW]: Arrakis -1, Salusa Secundus -2 on the Fatigue table, on top of terrain.
- **Reread the fantasy events.** Magic becomes old technology, a House's secret or a faith.

| Fatigue per leg, alone | Skill 40 | Skill 60 | Skill 70 |
|---|---|---|---|
| Road, mild world | 1.3 | 1.1 | 1.0 |
| Open country, mild world | 1.6 | 1.4 | 1.3 |
| Desert, Arrakis | 2.2 | 2.0 | 1.8 |
| Badlands, Salusa Secundus | 2.7 | 2.4 | 2.2 |

**By ornithopter** [NEW]: one Pilot roll and you're there. On a failure, you come down short, and start a crossing. In bad weather, roll at -20.

## 5. Crossing ground that hunts you [NEW]

Built like infiltration: collect SLs, get one warning, then it comes.

1. **Set the distance.** Short 6 SL, Long 9, Far 12.
2. **Set the Heat.** 1 for uneasy ground, 2 for bad, 4 if you're also loud, slow or lit up.
3. **Roll what fits:** Survival, Stealth, Track, Pilot or Athletics. Each failure adds 1 Heat.
4. **After each roll, D10.** Equal to or under Heat, and something notices.

**First time: a sign.** Choose one:
- **Press on.** The next hit is the thing itself.
- **Take cover.** Lose 3 SL and take 1 Fatigue. The sign passes and Heat returns to its start.
- **Give it something else.** Use up a lure: a thumper, a decoy, a bribe, a friend. Heat returns to its start.

**Second time: it's here.** Three rolls to get clear, with Athletics, Pilot, or whatever fits:

| SLs | |
|---|---|
| 6+ | Clear |
| 3-5 | Clear, but it takes something: your vehicle, your water, a companion |
| 0-2 | Caught |

**Caught** depends on what caught you. A patrol takes you prisoner. A worm kills you. Dead is dead.

### What notices you

| World | Sign | Arrival |
|---|---|---|
| Arrakis, open sand | Wormsign, or a brown line on the horizon | §6 |
| Caladan, open sea | The swell changes | The boat is lost |
| Giedi Prime, outside the cities | A light sweeps past | Slavers or a patrol |
| Salusa Secundus | Fresh tracks over yours | The pack |
| Tleilax, outside the visitors' quarter | A stranger greets you by name | You are escorted |

## 6. Arrakis

**On open sand,** Heat starts at 2 if you walk without rhythm, 4 if you walk normally. Fremen always walk without rhythm. Anyone else needs Survival 50.

When something notices, roll D10 once for what it is:

| D10 | |
|---|---|
| 1-6 | **Worm** |
| 7-8 | **Storm** |
| 9 | **People:** smugglers, Fremen, a House patrol |
| 10 | **The ground:** a dust basin, or drum sand. Drum sand turns the next hit into a worm. |

- **A shield or pulse-sword** switched on brings a worm at once, with no sign first. [*Dune* for the shield, DC for the pulse-sword, no-sign rule NEW]
- **On rock** you're safe from worms. That's what "clear" means. The edge isn't rock enough: a big one reaches the first ledge (D 174). Get up high or deep in.
- **In a closed basin** a shield still calls one, but it may not get in. Five Sardaukar lived long enough there to lose a fight (D 136, 140).
- **Thumper** (50): a lure, used once.
- **Your own shield,** switched on and thrown: a lure too, and you've lost the shield. The worm that comes is maddened, and neither water nor another lure stops it. [NEW, after *Children of Dune*]
- **Sandstorm:** a Damaging zone, 3 a round without shelter.
- **Coriolis storm:** 10 a round without shelter. Its static kills shields. Only the desperate fly: they ride the top of it, four hours or so, Pilot at -40, and the ship is scrap when it lands (D 147-158). [NEW number]
- **No stillsuit:** 2 Fatigue a day, on top of the journey. Two days is a problem. Four can kill.
- **Water is coin.** A liter buys what 10 coin would, and more from someone thirsty.

## 7. The odds

You have 60 in the skill you cross with and 50 in the one you run with. You press on after the sign.

| | Never noticed | It arrives | Caught | Caught, with one lure |
|---|---|---|---|---|
| Short, uneasy ground | 53% | 21% | 9% | 2% |
| Long, uneasy ground | 37% | 37% | 15% | 5% |
| Long, open sand, without rhythm | 26% | 48% | 19% | 9% |
| Long, open sand, walking normally | 13% | 66% | 26% | 17% |
| Far, open sand, without rhythm | 15% | 63% | 25% | 15% |

- **A lure halves the danger** on a long crossing, or better.
- **Taking cover every time** means it never arrives. A Long crossing of open sand then takes about nine rolls instead of four, and you pay in Fatigue.
- **At 40, don't walk.** On a Long crossing without rhythm, you're caught about half the time. Hire a guide and use their skill.

Not tested: prices, storms, ornithopters, Fatigue from taking cover, water.

## 8. In the campaign

- **Three worlds at most** in thirteen sessions. More and it's a tour.
- **Each world needs a step of the enemy's plan on it.** If nothing there moves the plan, it's a scene, or a rumor.
- **Leave a world and it goes on without you.** Unresolved cards there drop one stance, or someone else gets to them first.
- **"Right about" travels.** Let each world show a different side of the enemy's one good point.

## 9. Open

1. **How long before *Dune*?** The Harkonnens held Arrakis for eighty years before the Atreides came. Any year in that span works with this table.
2. **Riding worms:** left out. If you play Fremen, it needs its own rule.
