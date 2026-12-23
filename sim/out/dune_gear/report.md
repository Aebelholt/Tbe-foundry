# Dune on TBE: shields and Circumvent Shield (5000 fights per cell, max 30 rounds)

TBE only, no reference engine. Defender parries at the attacker's skill (melee) or Dodges at 30% (ranged). Rates are per hit unless named per attack. `shield_slowdown` = mean rounds vs the same weapon and skill against `none`. `incap_ever` under 100% means fights hit the round cap.

## Circumvent Shield cost: weapon CS + 0 (Holtzman: + 1 more)

| weapon | target | skill | cs_cost | hit_rate | wound_per_hit | shield_blocked | circumvent_rate | incap_by_r3 | incap_ever | mean_rounds | shield_slowdown |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kindjal | none | 50 | 2 | 38% | 100% | 0% | 0% | 20% | 100% | 8.5 | 1.00x |
| kindjal | vest | 50 | 2 | 37% | 86% | 0% | 0% | 15% | 99% | 10.2 | 1.20x |
| kindjal | battle_dress | 50 | 2 | 38% | 46% | 0% | 0% | 8% | 76% | 14.3 | 1.70x |
| kindjal | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 18% | 99% | 8.9 | 1.06x |
| kindjal | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 95% | 11.5 | 1.36x |
| kindjal | shield_dress | 50 | 3 | 38% | 54% | 46% | 54% | 15% | 94% | 11.7 | 1.38x |
| crysknife_venom | none | 50 | 2 | 38% | 100% | 0% | 0% | 50% | 100% | 5.0 | 1.00x |
| crysknife_venom | vest | 50 | 2 | 38% | 87% | 0% | 0% | 39% | 100% | 6.2 | 1.25x |
| crysknife_venom | battle_dress | 50 | 2 | 38% | 47% | 0% | 0% | 24% | 90% | 10.1 | 2.04x |
| crysknife_venom | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 42% | 100% | 5.8 | 1.17x |
| crysknife_venom | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 34% | 99% | 7.5 | 1.52x |
| crysknife_venom | shield_dress | 50 | 3 | 38% | 54% | 46% | 54% | 35% | 99% | 7.4 | 1.50x |
| rapier | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.00x |
| rapier | vest | 50 | 2 | 38% | 86% | 0% | 0% | 15% | 99% | 10.0 | 1.19x |
| rapier | battle_dress | 50 | 2 | 38% | 47% | 0% | 0% | 8% | 76% | 14.3 | 1.70x |
| rapier | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 19% | 99% | 8.9 | 1.06x |
| rapier | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 95% | 11.8 | 1.40x |
| rapier | shield_dress | 50 | 3 | 38% | 54% | 46% | 54% | 15% | 95% | 11.6 | 1.38x |
| broadsword | none | 50 | 3 | 38% | 100% | 0% | 0% | 28% | 100% | 6.5 | 1.00x |
| broadsword | vest | 50 | 3 | 38% | 100% | 0% | 0% | 17% | 100% | 8.4 | 1.28x |
| broadsword | battle_dress | 50 | 3 | 38% | 47% | 0% | 0% | 13% | 90% | 12.5 | 1.91x |
| broadsword | holtzman_semi | 50 | 4 | 38% | 68% | 32% | 0% | 20% | 99% | 8.7 | 1.32x |
| broadsword | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 13% | 88% | 12.3 | 1.87x |
| broadsword | shield_dress | 50 | 4 | 38% | 35% | 65% | 35% | 14% | 89% | 12.1 | 1.85x |
| pulse_sword | none | 50 | 3 | 38% | 100% | 0% | 0% | 28% | 100% | 6.6 | 1.00x |
| pulse_sword | vest | 50 | 3 | 37% | 100% | 0% | 0% | 22% | 100% | 7.6 | 1.17x |
| pulse_sword | battle_dress | 50 | 3 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.28x |
| pulse_sword | holtzman_semi | 50 | 4 | 37% | 68% | 32% | 0% | 19% | 99% | 9.0 | 1.37x |
| pulse_sword | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 13% | 88% | 12.1 | 1.85x |
| pulse_sword | shield_dress | 50 | 4 | 38% | 35% | 65% | 35% | 14% | 89% | 12.1 | 1.85x |
| lasgun_pistol | none | 50 | 5 | 64% | 100% | 0% | 0% | 57% | 100% | 3.5 | 1.00x |
| lasgun_pistol | vest | 50 | 5 | 65% | 100% | 0% | 0% | 39% | 100% | 4.5 | 1.30x |
| lasgun_pistol | battle_dress | 50 | 5 | 65% | 61% | 0% | 0% | 32% | 100% | 6.1 | 1.75x |
| lasgun_pistol | holtzman_semi | 50 | 6 | 65% | 56% | 44% | 0% | 31% | 100% | 5.9 | 1.71x |
| lasgun_pistol | holtzman_full | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun_pistol | shield_dress | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| maula_venom | none | 50 | 5 | 65% | 100% | 0% | 0% | 82% | 100% | 2.2 | 1.00x |
| maula_venom | vest | 50 | 5 | 65% | 80% | 0% | 0% | 69% | 100% | 3.0 | 1.33x |
| maula_venom | battle_dress | 50 | 5 | 65% | 61% | 0% | 0% | 56% | 100% | 4.1 | 1.83x |
| maula_venom | holtzman_semi | 50 | 6 | 65% | 56% | 44% | 0% | 60% | 100% | 3.8 | 1.69x |
| maula_venom | holtzman_full | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| maula_venom | shield_dress | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| stunner | none | 50 | 5 | 64% | 100% | 0% | 0% | 37% | 100% | 4.0 | 1.00x |
| stunner | vest | 50 | 5 | 65% | 81% | 0% | 0% | 20% | 100% | 5.2 | 1.30x |
| stunner | battle_dress | 50 | 5 | 65% | 50% | 0% | 0% | 19% | 100% | 6.5 | 1.62x |
| stunner | holtzman_semi | 50 | 6 | 64% | 57% | 43% | 0% | 22% | 100% | 5.7 | 1.40x |
| stunner | holtzman_full | 50 | 6 | 65% | 21% | 79% | 21% | 13% | 96% | 9.6 | 2.39x |
| stunner | shield_dress | 50 | 6 | 65% | 21% | 79% | 21% | 13% | 96% | 9.6 | 2.39x |

## Holtzman full shield, slowdown (Circumvent Shield = weapon CS + 1 surcharge + sweep)

| weapon | skill | CS+1 |
|---|---|---|
| kindjal | 50 | 1.36x (95%) |
| crysknife_venom | 50 | 1.52x (99%) |
| rapier | 50 | 1.40x (95%) |
| broadsword | 50 | 1.87x (88%) |
| pulse_sword | 50 | 1.85x (88%) |
| lasgun_pistol | 50 | never |
| maula_venom | 50 | never |
| stunner | 50 | 2.39x (96%) |
