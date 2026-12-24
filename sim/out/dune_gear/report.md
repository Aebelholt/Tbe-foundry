# Dune on TBE: shields and Circumvent Shield (5000 fights per cell, max 30 rounds)

TBE only, no reference engine. Defender parries at the attacker's skill (melee) or Dodges at 30% (ranged). Rates are per hit unless named per attack. `shield_slowdown` = mean rounds vs the same weapon and skill against `none`. `incap_ever` under 100% means fights hit the round cap.

## Circumvent Shield cost: weapon CS + 0 (Holtzman: + 1 more)

| weapon | target | skill | cs_cost | hit_rate | wound_per_hit | shield_blocked | circumvent_rate | incap_by_r3 | incap_ever | mean_rounds | shield_slowdown |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kindjal | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.6 | 1.00x |
| kindjal | vest | 50 | 2 | 37% | 86% | 0% | 0% | 15% | 99% | 10.3 | 1.20x |
| kindjal | battle_dress | 50 | 2 | 38% | 46% | 0% | 0% | 8% | 75% | 14.3 | 1.67x |
| kindjal | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 18% | 99% | 9.0 | 1.05x |
| kindjal | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 94% | 11.6 | 1.35x |
| kindjal | shield_dress | 50 | 3 | 38% | 54% | 46% | 54% | 15% | 94% | 11.7 | 1.37x |
| crysknife_venom | none | 50 | 2 | 38% | 100% | 0% | 0% | 50% | 100% | 5.0 | 1.00x |
| crysknife_venom | vest | 50 | 2 | 38% | 87% | 0% | 0% | 39% | 100% | 6.3 | 1.27x |
| crysknife_venom | battle_dress | 50 | 2 | 38% | 47% | 0% | 0% | 24% | 89% | 10.1 | 2.01x |
| crysknife_venom | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 42% | 100% | 5.8 | 1.15x |
| crysknife_venom | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 34% | 98% | 7.6 | 1.52x |
| crysknife_venom | shield_dress | 50 | 3 | 38% | 54% | 46% | 54% | 35% | 98% | 7.5 | 1.50x |
| rapier | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.00x |
| rapier | vest | 50 | 2 | 38% | 86% | 0% | 0% | 14% | 99% | 10.2 | 1.21x |
| rapier | battle_dress | 50 | 2 | 38% | 47% | 0% | 0% | 8% | 75% | 14.3 | 1.69x |
| rapier | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 19% | 99% | 9.0 | 1.06x |
| rapier | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 94% | 11.9 | 1.41x |
| rapier | shield_dress | 50 | 3 | 38% | 54% | 46% | 54% | 15% | 95% | 11.6 | 1.38x |
| broadsword | none | 50 | 3 | 38% | 100% | 0% | 0% | 27% | 100% | 6.7 | 1.00x |
| broadsword | vest | 50 | 3 | 37% | 100% | 0% | 0% | 17% | 100% | 8.6 | 1.30x |
| broadsword | battle_dress | 50 | 3 | 38% | 47% | 0% | 0% | 13% | 90% | 12.4 | 1.86x |
| broadsword | holtzman_semi | 50 | 4 | 38% | 68% | 32% | 0% | 20% | 99% | 8.9 | 1.33x |
| broadsword | holtzman_full | 50 | 4 | 38% | 34% | 66% | 34% | 13% | 88% | 12.4 | 1.86x |
| broadsword | shield_dress | 50 | 4 | 38% | 35% | 65% | 35% | 14% | 89% | 12.1 | 1.81x |
| pulse_sword | none | 50 | 3 | 38% | 100% | 0% | 0% | 28% | 100% | 6.7 | 1.00x |
| pulse_sword | vest | 50 | 3 | 38% | 100% | 0% | 0% | 21% | 100% | 7.7 | 1.15x |
| pulse_sword | battle_dress | 50 | 3 | 38% | 100% | 0% | 0% | 21% | 100% | 8.5 | 1.28x |
| pulse_sword | holtzman_semi | 50 | 4 | 37% | 68% | 32% | 0% | 19% | 99% | 9.0 | 1.35x |
| pulse_sword | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 14% | 88% | 12.2 | 1.82x |
| pulse_sword | shield_dress | 50 | 4 | 38% | 35% | 65% | 35% | 13% | 88% | 12.2 | 1.82x |
| lasgun_pistol | none | 50 | 5 | 65% | 100% | 0% | 0% | 56% | 100% | 3.5 | 1.00x |
| lasgun_pistol | vest | 50 | 5 | 65% | 100% | 0% | 0% | 38% | 100% | 4.5 | 1.30x |
| lasgun_pistol | battle_dress | 50 | 5 | 65% | 61% | 0% | 0% | 33% | 100% | 6.1 | 1.74x |
| lasgun_pistol | holtzman_semi | 50 | 6 | 65% | 56% | 44% | 0% | 30% | 100% | 6.1 | 1.73x |
| lasgun_pistol | holtzman_full | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun_pistol | shield_dress | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| maula_venom | none | 50 | 5 | 65% | 100% | 0% | 0% | 81% | 100% | 2.3 | 1.00x |
| maula_venom | vest | 50 | 5 | 65% | 81% | 0% | 0% | 69% | 100% | 3.0 | 1.32x |
| maula_venom | battle_dress | 50 | 5 | 65% | 61% | 0% | 0% | 56% | 100% | 4.1 | 1.80x |
| maula_venom | holtzman_semi | 50 | 6 | 65% | 56% | 44% | 0% | 59% | 100% | 3.9 | 1.68x |
| maula_venom | holtzman_full | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| maula_venom | shield_dress | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| stunner | none | 50 | 5 | 64% | 100% | 0% | 0% | 37% | 100% | 4.1 | 1.00x |
| stunner | vest | 50 | 5 | 65% | 81% | 0% | 0% | 21% | 100% | 5.3 | 1.29x |
| stunner | battle_dress | 50 | 5 | 65% | 50% | 0% | 0% | 18% | 100% | 6.6 | 1.62x |
| stunner | holtzman_semi | 50 | 6 | 64% | 57% | 43% | 0% | 23% | 100% | 5.7 | 1.41x |
| stunner | holtzman_full | 50 | 6 | 65% | 21% | 79% | 21% | 13% | 96% | 9.7 | 2.39x |
| stunner | shield_dress | 50 | 6 | 65% | 22% | 78% | 22% | 13% | 96% | 9.6 | 2.37x |

## Holtzman full shield, slowdown (Circumvent Shield = weapon CS + 1 surcharge + sweep)

| weapon | skill | CS+1 |
|---|---|---|
| kindjal | 50 | 1.35x (94%) |
| crysknife_venom | 50 | 1.52x (98%) |
| rapier | 50 | 1.41x (94%) |
| broadsword | 50 | 1.86x (88%) |
| pulse_sword | 50 | 1.82x (88%) |
| lasgun_pistol | 50 | never |
| maula_venom | 50 | never |
| stunner | 50 | 2.39x (96%) |
