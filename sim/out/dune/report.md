# Dune on TBE: shields and Circumvent Shield (20000 fights per cell, max 30 rounds)

TBE only, no reference engine. Defender parries at the attacker's skill (melee) or Dodges at 30% (ranged). Rates are per hit unless named per attack. `shield_slowdown` = mean rounds vs the same weapon and skill against `none`. `incap_ever` under 100% means fights hit the round cap.

## Circumvent Shield cost: weapon CS + 0 (Holtzman: + 1 more)

| weapon | target | skill | cs_cost | hit_rate | wound_per_hit | shield_blocked | circumvent_rate | incap_by_r3 | incap_ever | mean_rounds | shield_slowdown |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bodkin | none | 30 | 2 | 26% | 100% | 0% | 0% | 9% | 86% | 14.0 | 1.00x |
| bodkin | mail | 30 | 2 | 26% | 73% | 0% | 0% | 4% | 65% | 16.2 | 1.16x |
| bodkin | medium_shield | 30 | 2 | 26% | 44% | 56% | 44% | 6% | 57% | 15.2 | 1.08x |
| bodkin | holtzman_semi | 30 | 3 | 26% | 60% | 40% | 0% | 5% | 70% | 15.6 | 1.11x |
| bodkin | holtzman_full | 30 | 3 | 26% | 12% | 88% | 12% | 3% | 29% | 15.2 | 1.08x |
| bodkin | none | 50 | 2 | 38% | 100% | 0% | 0% | 17% | 99% | 9.8 | 1.00x |
| bodkin | mail | 50 | 2 | 38% | 87% | 0% | 0% | 11% | 98% | 11.5 | 1.18x |
| bodkin | medium_shield | 50 | 2 | 38% | 72% | 28% | 72% | 14% | 96% | 11.6 | 1.18x |
| bodkin | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 14% | 99% | 10.2 | 1.04x |
| bodkin | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 12% | 90% | 12.6 | 1.29x |
| bodkin | none | 70 | 2 | 46% | 100% | 0% | 0% | 23% | 100% | 7.4 | 1.00x |
| bodkin | mail | 70 | 2 | 46% | 93% | 0% | 0% | 17% | 100% | 8.3 | 1.12x |
| bodkin | medium_shield | 70 | 2 | 46% | 85% | 15% | 85% | 21% | 100% | 8.1 | 1.09x |
| bodkin | holtzman_semi | 70 | 3 | 46% | 89% | 11% | 0% | 23% | 100% | 7.2 | 0.97x |
| bodkin | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 20% | 100% | 8.8 | 1.18x |
| kindjal | none | 30 | 2 | 26% | 100% | 0% | 0% | 12% | 94% | 12.4 | 1.00x |
| kindjal | mail | 30 | 2 | 26% | 73% | 0% | 0% | 6% | 78% | 15.5 | 1.25x |
| kindjal | medium_shield | 30 | 2 | 26% | 44% | 56% | 44% | 7% | 66% | 14.6 | 1.18x |
| kindjal | holtzman_semi | 30 | 3 | 26% | 60% | 40% | 0% | 7% | 78% | 14.5 | 1.17x |
| kindjal | holtzman_full | 30 | 3 | 26% | 12% | 88% | 12% | 4% | 33% | 14.9 | 1.20x |
| kindjal | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.00x |
| kindjal | mail | 50 | 2 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.20x |
| kindjal | medium_shield | 50 | 2 | 38% | 72% | 28% | 72% | 17% | 98% | 10.2 | 1.21x |
| kindjal | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 18% | 99% | 9.1 | 1.08x |
| kindjal | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 94% | 11.6 | 1.37x |
| kindjal | none | 70 | 2 | 46% | 100% | 0% | 0% | 29% | 100% | 6.3 | 1.00x |
| kindjal | mail | 70 | 2 | 46% | 93% | 0% | 0% | 21% | 100% | 7.3 | 1.15x |
| kindjal | medium_shield | 70 | 2 | 46% | 85% | 15% | 85% | 26% | 100% | 7.1 | 1.13x |
| kindjal | holtzman_semi | 70 | 3 | 46% | 89% | 11% | 0% | 28% | 100% | 6.4 | 1.01x |
| kindjal | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 24% | 100% | 7.8 | 1.23x |
| rapier | none | 30 | 2 | 26% | 100% | 0% | 0% | 12% | 94% | 12.4 | 1.00x |
| rapier | mail | 30 | 2 | 26% | 73% | 0% | 0% | 6% | 78% | 15.4 | 1.24x |
| rapier | medium_shield | 30 | 2 | 25% | 44% | 56% | 44% | 7% | 65% | 14.6 | 1.18x |
| rapier | holtzman_semi | 30 | 3 | 26% | 60% | 40% | 0% | 7% | 78% | 14.5 | 1.16x |
| rapier | holtzman_full | 30 | 3 | 26% | 11% | 89% | 11% | 3% | 32% | 15.0 | 1.21x |
| rapier | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.3 | 1.00x |
| rapier | mail | 50 | 2 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.21x |
| rapier | medium_shield | 50 | 2 | 38% | 72% | 28% | 72% | 18% | 98% | 10.1 | 1.21x |
| rapier | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 18% | 99% | 9.1 | 1.09x |
| rapier | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 95% | 11.7 | 1.41x |
| rapier | none | 70 | 2 | 46% | 100% | 0% | 0% | 29% | 100% | 6.4 | 1.00x |
| rapier | mail | 70 | 2 | 46% | 93% | 0% | 0% | 21% | 100% | 7.2 | 1.14x |
| rapier | medium_shield | 70 | 2 | 46% | 84% | 16% | 84% | 26% | 100% | 7.0 | 1.10x |
| rapier | holtzman_semi | 70 | 3 | 46% | 89% | 11% | 0% | 27% | 100% | 6.4 | 1.01x |
| rapier | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 24% | 100% | 7.7 | 1.21x |
| broadsword | none | 30 | 3 | 26% | 100% | 0% | 0% | 18% | 99% | 10.0 | 1.00x |
| broadsword | mail | 30 | 3 | 26% | 59% | 0% | 0% | 5% | 80% | 15.6 | 1.57x |
| broadsword | medium_shield | 30 | 3 | 26% | 12% | 88% | 12% | 5% | 39% | 14.6 | 1.46x |
| broadsword | holtzman_semi | 30 | 4 | 26% | 38% | 62% | 0% | 5% | 63% | 15.8 | 1.59x |
| broadsword | holtzman_full | 30 | 4 | 26% | 12% | 88% | 12% | 4% | 38% | 14.5 | 1.45x |
| broadsword | none | 50 | 3 | 38% | 100% | 0% | 0% | 29% | 100% | 6.5 | 1.00x |
| broadsword | mail | 50 | 3 | 38% | 79% | 0% | 0% | 16% | 100% | 9.0 | 1.38x |
| broadsword | medium_shield | 50 | 3 | 38% | 54% | 46% | 54% | 19% | 98% | 10.0 | 1.54x |
| broadsword | holtzman_semi | 50 | 4 | 38% | 68% | 32% | 0% | 20% | 99% | 8.9 | 1.37x |
| broadsword | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 14% | 88% | 12.1 | 1.86x |
| broadsword | none | 70 | 3 | 46% | 100% | 0% | 0% | 38% | 100% | 5.1 | 1.00x |
| broadsword | mail | 70 | 3 | 46% | 88% | 0% | 0% | 27% | 100% | 6.2 | 1.22x |
| broadsword | medium_shield | 70 | 3 | 46% | 74% | 26% | 74% | 31% | 100% | 6.3 | 1.25x |
| broadsword | holtzman_semi | 70 | 4 | 46% | 82% | 18% | 0% | 32% | 100% | 5.8 | 1.15x |
| broadsword | holtzman_full | 70 | 4 | 46% | 62% | 38% | 62% | 27% | 100% | 7.3 | 1.45x |
| longsword_2h | none | 30 | 5 | 26% | 100% | 0% | 0% | 20% | 99% | 9.2 | 1.00x |
| longsword_2h | mail | 30 | 5 | 26% | 59% | 0% | 0% | 5% | 83% | 15.3 | 1.65x |
| longsword_2h | medium_shield | 30 | 5 | 26% | 100% | 0% | 8% | 7% | 71% | 15.0 | 1.62x |
| longsword_2h | holtzman_semi | 30 | 6 | 26% | 34% | 66% | 0% | 4% | 59% | 16.1 | 1.75x |
| longsword_2h | holtzman_full | 30 | 6 | 26% | 4% | 96% | 4% | 1% | 13% | 15.4 | 1.67x |
| longsword_2h | none | 50 | 5 | 38% | 100% | 0% | 0% | 32% | 100% | 5.9 | 1.00x |
| longsword_2h | mail | 50 | 5 | 38% | 76% | 0% | 0% | 15% | 100% | 9.2 | 1.55x |
| longsword_2h | medium_shield | 50 | 5 | 38% | 100% | 0% | 10% | 15% | 97% | 11.0 | 1.85x |
| longsword_2h | holtzman_semi | 50 | 6 | 38% | 38% | 62% | 0% | 9% | 88% | 13.5 | 2.27x |
| longsword_2h | holtzman_full | 50 | 6 | 38% | 8% | 92% | 8% | 5% | 41% | 14.6 | 2.46x |
| longsword_2h | none | 70 | 5 | 46% | 100% | 0% | 0% | 42% | 100% | 4.7 | 1.00x |
| longsword_2h | mail | 70 | 5 | 46% | 86% | 0% | 0% | 27% | 100% | 6.2 | 1.33x |
| longsword_2h | medium_shield | 70 | 5 | 46% | 100% | 0% | 46% | 30% | 100% | 6.5 | 1.40x |
| longsword_2h | holtzman_semi | 70 | 6 | 46% | 63% | 37% | 0% | 25% | 100% | 7.3 | 1.56x |
| longsword_2h | holtzman_full | 70 | 6 | 46% | 29% | 71% | 29% | 15% | 92% | 11.4 | 2.45x |
| lasgun | none | 30 | 5 | 45% | 100% | 0% | 0% | 43% | 100% | 4.6 | 1.00x |
| lasgun | mail | 30 | 5 | 45% | 100% | 0% | 0% | 25% | 100% | 6.4 | 1.40x |
| lasgun | medium_shield | 30 | 5 | 45% | 100% | 0% | 9% | 23% | 100% | 7.9 | 1.72x |
| lasgun | holtzman_semi | 30 | 6 | 45% | 37% | 63% | 0% | 11% | 94% | 12.0 | 2.63x |
| lasgun | holtzman_full | 30 | 6 | 45% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 50 | 5 | 65% | 100% | 0% | 0% | 68% | 100% | 3.0 | 1.00x |
| lasgun | mail | 50 | 5 | 65% | 100% | 0% | 0% | 50% | 100% | 3.9 | 1.29x |
| lasgun | medium_shield | 50 | 5 | 64% | 100% | 0% | 36% | 46% | 100% | 4.2 | 1.42x |
| lasgun | holtzman_semi | 50 | 6 | 65% | 56% | 44% | 0% | 37% | 100% | 5.3 | 1.77x |
| lasgun | holtzman_full | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 70 | 5 | 84% | 100% | 0% | 0% | 90% | 100% | 2.2 | 1.00x |
| lasgun | mail | 70 | 5 | 85% | 100% | 0% | 0% | 79% | 100% | 2.6 | 1.21x |
| lasgun | medium_shield | 70 | 5 | 85% | 100% | 0% | 52% | 72% | 100% | 2.8 | 1.27x |
| lasgun | holtzman_semi | 70 | 6 | 85% | 66% | 34% | 0% | 64% | 100% | 3.2 | 1.47x |
| lasgun | holtzman_full | 70 | 6 | 85% | 0% | 100% | 0% | 0% | 0% | - | - |

## Holtzman full shield, slowdown (Circumvent Shield = weapon CS + 1 surcharge + sweep)

| weapon | skill | CS+1 |
|---|---|---|
| bodkin | 30 | 1.08x (29%) |
| bodkin | 50 | 1.29x (90%) |
| bodkin | 70 | 1.18x (100%) |
| kindjal | 30 | 1.20x (33%) |
| kindjal | 50 | 1.37x (94%) |
| kindjal | 70 | 1.23x (100%) |
| rapier | 30 | 1.21x (32%) |
| rapier | 50 | 1.41x (95%) |
| rapier | 70 | 1.21x (100%) |
| broadsword | 30 | 1.45x (38%) |
| broadsword | 50 | 1.86x (88%) |
| broadsword | 70 | 1.45x (100%) |
| longsword_2h | 30 | 1.67x (13%) |
| longsword_2h | 50 | 2.46x (41%) |
| longsword_2h | 70 | 2.45x (92%) |
| lasgun | 30 | never |
| lasgun | 50 | never |
| lasgun | 70 | never |
