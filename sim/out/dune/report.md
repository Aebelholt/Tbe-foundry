# Dune on TBE: shields and Circumvent Shield (20000 fights per cell, max 30 rounds)

TBE only, no reference engine. Defender parries at the attacker's skill (melee) or Dodges at 30% (ranged). Rates are per hit unless named per attack. `shield_slowdown` = mean rounds vs the same weapon and skill against `none`. `incap_ever` under 100% means fights hit the round cap.

## Circumvent Shield cost: weapon CS + 0

| weapon | target | skill | cs_cost | hit_rate | wound_per_hit | shield_blocked | circumvent_rate | incap_by_r3 | incap_ever | mean_rounds | shield_slowdown |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bodkin | none | 30 | 2 | 26% | 100% | 0% | 0% | 9% | 86% | 14.0 | 1.00x |
| bodkin | mail | 30 | 2 | 26% | 73% | 0% | 0% | 4% | 65% | 16.2 | 1.16x |
| bodkin | medium_shield | 30 | 2 | 26% | 44% | 56% | 44% | 6% | 57% | 15.2 | 1.08x |
| bodkin | holtzman_semi | 30 | 2 | 26% | 60% | 40% | 0% | 5% | 70% | 15.6 | 1.11x |
| bodkin | holtzman_full | 30 | 2 | 26% | 44% | 56% | 44% | 6% | 56% | 15.1 | 1.08x |
| bodkin | none | 50 | 2 | 38% | 100% | 0% | 0% | 18% | 99% | 9.7 | 1.00x |
| bodkin | mail | 50 | 2 | 38% | 87% | 0% | 0% | 12% | 98% | 11.5 | 1.18x |
| bodkin | medium_shield | 50 | 2 | 38% | 72% | 28% | 72% | 14% | 96% | 11.6 | 1.19x |
| bodkin | holtzman_semi | 50 | 2 | 38% | 80% | 20% | 0% | 14% | 99% | 10.2 | 1.05x |
| bodkin | holtzman_full | 50 | 2 | 38% | 72% | 28% | 72% | 14% | 96% | 11.5 | 1.18x |
| bodkin | none | 70 | 2 | 46% | 100% | 0% | 0% | 23% | 100% | 7.5 | 1.00x |
| bodkin | mail | 70 | 2 | 46% | 93% | 0% | 0% | 18% | 100% | 8.3 | 1.11x |
| bodkin | medium_shield | 70 | 2 | 46% | 84% | 16% | 84% | 21% | 100% | 8.2 | 1.10x |
| bodkin | holtzman_semi | 70 | 2 | 46% | 89% | 11% | 0% | 23% | 100% | 7.2 | 0.97x |
| bodkin | holtzman_full | 70 | 2 | 46% | 84% | 16% | 84% | 22% | 100% | 8.2 | 1.10x |
| kindjal | none | 30 | 2 | 26% | 100% | 0% | 0% | 12% | 94% | 12.4 | 1.00x |
| kindjal | mail | 30 | 2 | 26% | 73% | 0% | 0% | 6% | 78% | 15.6 | 1.26x |
| kindjal | medium_shield | 30 | 2 | 26% | 44% | 56% | 44% | 7% | 65% | 14.7 | 1.18x |
| kindjal | holtzman_semi | 30 | 2 | 26% | 60% | 40% | 0% | 7% | 78% | 14.5 | 1.17x |
| kindjal | holtzman_full | 30 | 2 | 26% | 44% | 56% | 44% | 7% | 65% | 14.6 | 1.18x |
| kindjal | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.00x |
| kindjal | mail | 50 | 2 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.20x |
| kindjal | medium_shield | 50 | 2 | 38% | 72% | 28% | 72% | 17% | 98% | 10.2 | 1.22x |
| kindjal | holtzman_semi | 50 | 2 | 38% | 80% | 20% | 0% | 18% | 99% | 9.0 | 1.08x |
| kindjal | holtzman_full | 50 | 2 | 38% | 72% | 28% | 72% | 18% | 99% | 10.1 | 1.21x |
| kindjal | none | 70 | 2 | 46% | 100% | 0% | 0% | 28% | 100% | 6.4 | 1.00x |
| kindjal | mail | 70 | 2 | 46% | 93% | 0% | 0% | 21% | 100% | 7.2 | 1.14x |
| kindjal | medium_shield | 70 | 2 | 46% | 84% | 16% | 84% | 26% | 100% | 7.1 | 1.12x |
| kindjal | holtzman_semi | 70 | 2 | 46% | 89% | 11% | 0% | 27% | 100% | 6.4 | 1.01x |
| kindjal | holtzman_full | 70 | 2 | 46% | 84% | 16% | 84% | 27% | 100% | 7.1 | 1.11x |
| rapier | none | 30 | 2 | 26% | 100% | 0% | 0% | 12% | 94% | 12.5 | 1.00x |
| rapier | mail | 30 | 2 | 26% | 73% | 0% | 0% | 6% | 77% | 15.4 | 1.24x |
| rapier | medium_shield | 30 | 2 | 26% | 44% | 56% | 44% | 7% | 65% | 14.6 | 1.18x |
| rapier | holtzman_semi | 30 | 2 | 26% | 60% | 40% | 0% | 7% | 78% | 14.5 | 1.17x |
| rapier | holtzman_full | 30 | 2 | 26% | 44% | 56% | 44% | 7% | 65% | 14.7 | 1.18x |
| rapier | none | 50 | 2 | 38% | 100% | 0% | 0% | 21% | 100% | 8.3 | 1.00x |
| rapier | mail | 50 | 2 | 38% | 86% | 0% | 0% | 14% | 99% | 10.2 | 1.22x |
| rapier | medium_shield | 50 | 2 | 38% | 72% | 28% | 72% | 17% | 98% | 10.2 | 1.22x |
| rapier | holtzman_semi | 50 | 2 | 38% | 80% | 20% | 0% | 18% | 99% | 9.0 | 1.09x |
| rapier | holtzman_full | 50 | 2 | 38% | 72% | 28% | 72% | 17% | 98% | 10.2 | 1.22x |
| rapier | none | 70 | 2 | 46% | 100% | 0% | 0% | 28% | 100% | 6.4 | 1.00x |
| rapier | mail | 70 | 2 | 46% | 93% | 0% | 0% | 22% | 100% | 7.3 | 1.14x |
| rapier | medium_shield | 70 | 2 | 46% | 85% | 15% | 85% | 26% | 100% | 7.1 | 1.11x |
| rapier | holtzman_semi | 70 | 2 | 46% | 89% | 11% | 0% | 28% | 100% | 6.4 | 1.00x |
| rapier | holtzman_full | 70 | 2 | 46% | 84% | 16% | 84% | 26% | 100% | 7.0 | 1.10x |
| broadsword | none | 30 | 3 | 26% | 100% | 0% | 0% | 18% | 99% | 9.9 | 1.00x |
| broadsword | mail | 30 | 3 | 26% | 58% | 0% | 0% | 5% | 80% | 15.7 | 1.58x |
| broadsword | medium_shield | 30 | 3 | 26% | 12% | 88% | 12% | 5% | 39% | 14.7 | 1.48x |
| broadsword | holtzman_semi | 30 | 3 | 26% | 38% | 62% | 0% | 5% | 63% | 15.9 | 1.60x |
| broadsword | holtzman_full | 30 | 3 | 26% | 11% | 89% | 11% | 5% | 38% | 14.5 | 1.46x |
| broadsword | none | 50 | 3 | 38% | 100% | 0% | 0% | 29% | 100% | 6.5 | 1.00x |
| broadsword | mail | 50 | 3 | 38% | 79% | 0% | 0% | 17% | 100% | 9.0 | 1.39x |
| broadsword | medium_shield | 50 | 3 | 38% | 54% | 46% | 54% | 18% | 98% | 10.0 | 1.54x |
| broadsword | holtzman_semi | 50 | 3 | 38% | 68% | 32% | 0% | 19% | 99% | 8.9 | 1.37x |
| broadsword | holtzman_full | 50 | 3 | 38% | 55% | 45% | 55% | 19% | 98% | 10.0 | 1.54x |
| broadsword | none | 70 | 3 | 46% | 100% | 0% | 0% | 38% | 100% | 5.1 | 1.00x |
| broadsword | mail | 70 | 3 | 46% | 88% | 0% | 0% | 27% | 100% | 6.2 | 1.23x |
| broadsword | medium_shield | 70 | 3 | 46% | 74% | 26% | 74% | 31% | 100% | 6.4 | 1.26x |
| broadsword | holtzman_semi | 70 | 3 | 46% | 82% | 18% | 0% | 32% | 100% | 5.8 | 1.15x |
| broadsword | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 31% | 100% | 6.3 | 1.25x |
| longsword_2h | none | 30 | 5 | 26% | 100% | 0% | 0% | 20% | 99% | 9.2 | 1.00x |
| longsword_2h | mail | 30 | 5 | 26% | 59% | 0% | 0% | 6% | 83% | 15.1 | 1.64x |
| longsword_2h | medium_shield | 30 | 5 | 26% | 100% | 0% | 8% | 6% | 71% | 15.1 | 1.64x |
| longsword_2h | holtzman_semi | 30 | 5 | 26% | 35% | 65% | 0% | 4% | 60% | 16.2 | 1.76x |
| longsword_2h | holtzman_full | 30 | 5 | 26% | 8% | 92% | 8% | 3% | 29% | 15.2 | 1.65x |
| longsword_2h | none | 50 | 5 | 38% | 100% | 0% | 0% | 32% | 100% | 5.9 | 1.00x |
| longsword_2h | mail | 50 | 5 | 38% | 76% | 0% | 0% | 16% | 100% | 9.2 | 1.54x |
| longsword_2h | medium_shield | 50 | 5 | 38% | 100% | 0% | 10% | 15% | 97% | 11.0 | 1.86x |
| longsword_2h | holtzman_semi | 50 | 5 | 38% | 38% | 62% | 0% | 8% | 88% | 13.5 | 2.27x |
| longsword_2h | holtzman_full | 50 | 5 | 38% | 10% | 90% | 10% | 6% | 53% | 14.2 | 2.40x |
| longsword_2h | none | 70 | 5 | 46% | 100% | 0% | 0% | 43% | 100% | 4.6 | 1.00x |
| longsword_2h | mail | 70 | 5 | 46% | 85% | 0% | 0% | 27% | 100% | 6.2 | 1.34x |
| longsword_2h | medium_shield | 70 | 5 | 46% | 100% | 0% | 46% | 30% | 100% | 6.5 | 1.41x |
| longsword_2h | holtzman_semi | 70 | 5 | 46% | 63% | 37% | 0% | 25% | 100% | 7.3 | 1.58x |
| longsword_2h | holtzman_full | 70 | 5 | 46% | 46% | 54% | 46% | 23% | 99% | 8.6 | 1.87x |
| lasgun | none | 30 | 5 | 45% | 100% | 0% | 0% | 43% | 100% | 4.5 | 1.00x |
| lasgun | mail | 30 | 5 | 45% | 100% | 0% | 0% | 25% | 100% | 6.4 | 1.41x |
| lasgun | medium_shield | 30 | 5 | 45% | 100% | 0% | 9% | 22% | 100% | 7.8 | 1.73x |
| lasgun | holtzman_semi | 30 | 5 | 45% | 37% | 63% | 0% | 11% | 95% | 12.0 | 2.66x |
| lasgun | holtzman_full | 30 | 5 | 45% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 50 | 5 | 65% | 100% | 0% | 0% | 68% | 100% | 3.0 | 1.00x |
| lasgun | mail | 50 | 5 | 65% | 100% | 0% | 0% | 50% | 100% | 3.8 | 1.28x |
| lasgun | medium_shield | 50 | 5 | 65% | 100% | 0% | 37% | 47% | 100% | 4.2 | 1.40x |
| lasgun | holtzman_semi | 50 | 5 | 65% | 56% | 44% | 0% | 36% | 100% | 5.3 | 1.77x |
| lasgun | holtzman_full | 50 | 5 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 70 | 5 | 85% | 100% | 0% | 0% | 90% | 100% | 2.2 | 1.00x |
| lasgun | mail | 70 | 5 | 85% | 100% | 0% | 0% | 79% | 100% | 2.7 | 1.23x |
| lasgun | medium_shield | 70 | 5 | 85% | 100% | 0% | 51% | 72% | 100% | 2.8 | 1.29x |
| lasgun | holtzman_semi | 70 | 5 | 85% | 67% | 33% | 0% | 65% | 100% | 3.2 | 1.48x |
| lasgun | holtzman_full | 70 | 5 | 85% | 0% | 100% | 0% | 0% | 0% | - | - |

## Circumvent Shield cost: weapon CS + 1

| weapon | target | skill | cs_cost | hit_rate | wound_per_hit | shield_blocked | circumvent_rate | incap_by_r3 | incap_ever | mean_rounds | shield_slowdown |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bodkin | none | 30 | 3 | 26% | 100% | 0% | 0% | 9% | 86% | 13.8 | 1.00x |
| bodkin | mail | 30 | 3 | 26% | 73% | 0% | 0% | 4% | 65% | 16.2 | 1.17x |
| bodkin | medium_shield | 30 | 3 | 26% | 12% | 88% | 12% | 3% | 29% | 15.3 | 1.10x |
| bodkin | holtzman_semi | 30 | 3 | 26% | 60% | 40% | 0% | 5% | 71% | 15.6 | 1.12x |
| bodkin | holtzman_full | 30 | 3 | 26% | 12% | 88% | 12% | 3% | 29% | 15.1 | 1.09x |
| bodkin | none | 50 | 3 | 38% | 100% | 0% | 0% | 17% | 99% | 9.9 | 1.00x |
| bodkin | mail | 50 | 3 | 38% | 86% | 0% | 0% | 11% | 98% | 11.6 | 1.18x |
| bodkin | medium_shield | 50 | 3 | 38% | 54% | 46% | 54% | 12% | 91% | 12.7 | 1.28x |
| bodkin | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 14% | 99% | 10.2 | 1.04x |
| bodkin | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 12% | 91% | 12.6 | 1.28x |
| bodkin | none | 70 | 3 | 46% | 100% | 0% | 0% | 24% | 100% | 7.4 | 1.00x |
| bodkin | mail | 70 | 3 | 46% | 93% | 0% | 0% | 18% | 100% | 8.2 | 1.12x |
| bodkin | medium_shield | 70 | 3 | 46% | 74% | 26% | 74% | 20% | 100% | 8.8 | 1.19x |
| bodkin | holtzman_semi | 70 | 3 | 46% | 89% | 11% | 0% | 23% | 100% | 7.2 | 0.98x |
| bodkin | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 20% | 100% | 8.8 | 1.19x |
| kindjal | none | 30 | 3 | 26% | 100% | 0% | 0% | 12% | 94% | 12.4 | 1.00x |
| kindjal | mail | 30 | 3 | 26% | 73% | 0% | 0% | 6% | 78% | 15.5 | 1.25x |
| kindjal | medium_shield | 30 | 3 | 26% | 11% | 89% | 11% | 3% | 33% | 15.0 | 1.21x |
| kindjal | holtzman_semi | 30 | 3 | 26% | 60% | 40% | 0% | 7% | 78% | 14.5 | 1.17x |
| kindjal | holtzman_full | 30 | 3 | 26% | 11% | 89% | 11% | 3% | 33% | 15.1 | 1.22x |
| kindjal | none | 50 | 3 | 38% | 100% | 0% | 0% | 21% | 100% | 8.3 | 1.00x |
| kindjal | mail | 50 | 3 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.21x |
| kindjal | medium_shield | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 95% | 11.7 | 1.41x |
| kindjal | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 18% | 99% | 9.1 | 1.09x |
| kindjal | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 15% | 94% | 11.6 | 1.40x |
| kindjal | none | 70 | 3 | 46% | 100% | 0% | 0% | 29% | 100% | 6.3 | 1.00x |
| kindjal | mail | 70 | 3 | 46% | 93% | 0% | 0% | 22% | 100% | 7.3 | 1.15x |
| kindjal | medium_shield | 70 | 3 | 46% | 74% | 26% | 74% | 24% | 100% | 7.7 | 1.21x |
| kindjal | holtzman_semi | 70 | 3 | 46% | 89% | 11% | 0% | 27% | 100% | 6.4 | 1.01x |
| kindjal | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 24% | 100% | 7.7 | 1.22x |
| rapier | none | 30 | 3 | 26% | 100% | 0% | 0% | 12% | 94% | 12.5 | 1.00x |
| rapier | mail | 30 | 3 | 26% | 73% | 0% | 0% | 6% | 78% | 15.5 | 1.24x |
| rapier | medium_shield | 30 | 3 | 26% | 12% | 88% | 12% | 3% | 33% | 15.1 | 1.21x |
| rapier | holtzman_semi | 30 | 3 | 26% | 60% | 40% | 0% | 7% | 79% | 14.6 | 1.17x |
| rapier | holtzman_full | 30 | 3 | 26% | 12% | 88% | 12% | 4% | 33% | 14.7 | 1.18x |
| rapier | none | 50 | 3 | 38% | 100% | 0% | 0% | 21% | 100% | 8.3 | 1.00x |
| rapier | mail | 50 | 3 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.21x |
| rapier | medium_shield | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 94% | 11.6 | 1.40x |
| rapier | holtzman_semi | 50 | 3 | 38% | 80% | 20% | 0% | 18% | 99% | 9.0 | 1.08x |
| rapier | holtzman_full | 50 | 3 | 38% | 54% | 46% | 54% | 14% | 94% | 11.6 | 1.39x |
| rapier | none | 70 | 3 | 46% | 100% | 0% | 0% | 29% | 100% | 6.3 | 1.00x |
| rapier | mail | 70 | 3 | 46% | 93% | 0% | 0% | 22% | 100% | 7.2 | 1.14x |
| rapier | medium_shield | 70 | 3 | 46% | 74% | 26% | 74% | 23% | 100% | 7.8 | 1.24x |
| rapier | holtzman_semi | 70 | 3 | 46% | 89% | 11% | 0% | 28% | 100% | 6.4 | 1.01x |
| rapier | holtzman_full | 70 | 3 | 46% | 74% | 26% | 74% | 24% | 100% | 7.7 | 1.21x |
| broadsword | none | 30 | 4 | 26% | 100% | 0% | 0% | 18% | 99% | 9.9 | 1.00x |
| broadsword | mail | 30 | 4 | 26% | 59% | 0% | 0% | 5% | 80% | 15.6 | 1.58x |
| broadsword | medium_shield | 30 | 4 | 26% | 12% | 88% | 12% | 4% | 39% | 14.5 | 1.47x |
| broadsword | holtzman_semi | 30 | 4 | 26% | 39% | 61% | 0% | 5% | 63% | 15.8 | 1.60x |
| broadsword | holtzman_full | 30 | 4 | 26% | 12% | 88% | 12% | 4% | 39% | 14.8 | 1.50x |
| broadsword | none | 50 | 4 | 38% | 100% | 0% | 0% | 29% | 100% | 6.5 | 1.00x |
| broadsword | mail | 50 | 4 | 38% | 79% | 0% | 0% | 16% | 100% | 9.0 | 1.38x |
| broadsword | medium_shield | 50 | 4 | 38% | 47% | 53% | 35% | 15% | 93% | 11.5 | 1.75x |
| broadsword | holtzman_semi | 50 | 4 | 38% | 68% | 32% | 0% | 19% | 99% | 8.9 | 1.36x |
| broadsword | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 13% | 88% | 12.1 | 1.85x |
| broadsword | none | 70 | 4 | 46% | 100% | 0% | 0% | 38% | 100% | 5.1 | 1.00x |
| broadsword | mail | 70 | 4 | 46% | 88% | 0% | 0% | 26% | 100% | 6.2 | 1.23x |
| broadsword | medium_shield | 70 | 4 | 46% | 68% | 32% | 62% | 28% | 100% | 7.0 | 1.39x |
| broadsword | holtzman_semi | 70 | 4 | 46% | 83% | 17% | 0% | 32% | 100% | 5.9 | 1.16x |
| broadsword | holtzman_full | 70 | 4 | 46% | 62% | 38% | 62% | 27% | 100% | 7.4 | 1.46x |
| longsword_2h | none | 30 | 6 | 25% | 100% | 0% | 0% | 20% | 99% | 9.3 | 1.00x |
| longsword_2h | mail | 30 | 6 | 26% | 58% | 0% | 0% | 6% | 82% | 15.2 | 1.65x |
| longsword_2h | medium_shield | 30 | 6 | 26% | 100% | 0% | 4% | 5% | 68% | 15.6 | 1.69x |
| longsword_2h | holtzman_semi | 30 | 6 | 26% | 34% | 66% | 0% | 4% | 60% | 16.2 | 1.75x |
| longsword_2h | holtzman_full | 30 | 6 | 26% | 4% | 96% | 4% | 1% | 12% | 15.7 | 1.69x |
| longsword_2h | none | 50 | 6 | 38% | 100% | 0% | 0% | 33% | 100% | 5.9 | 1.00x |
| longsword_2h | mail | 50 | 6 | 38% | 76% | 0% | 0% | 16% | 99% | 9.2 | 1.55x |
| longsword_2h | medium_shield | 50 | 6 | 38% | 100% | 0% | 8% | 14% | 97% | 11.2 | 1.91x |
| longsword_2h | holtzman_semi | 50 | 6 | 38% | 38% | 62% | 0% | 8% | 88% | 13.6 | 2.30x |
| longsword_2h | holtzman_full | 50 | 6 | 38% | 8% | 92% | 8% | 5% | 41% | 14.6 | 2.49x |
| longsword_2h | none | 70 | 6 | 46% | 100% | 0% | 0% | 42% | 100% | 4.6 | 1.00x |
| longsword_2h | mail | 70 | 6 | 46% | 85% | 0% | 0% | 27% | 100% | 6.2 | 1.33x |
| longsword_2h | medium_shield | 70 | 6 | 46% | 100% | 0% | 29% | 25% | 100% | 7.4 | 1.60x |
| longsword_2h | holtzman_semi | 70 | 6 | 46% | 63% | 37% | 0% | 25% | 100% | 7.2 | 1.56x |
| longsword_2h | holtzman_full | 70 | 6 | 46% | 29% | 71% | 29% | 15% | 92% | 11.3 | 2.44x |
| lasgun | none | 30 | 6 | 45% | 100% | 0% | 0% | 43% | 100% | 4.6 | 1.00x |
| lasgun | mail | 30 | 6 | 45% | 100% | 0% | 0% | 25% | 100% | 6.4 | 1.41x |
| lasgun | medium_shield | 30 | 6 | 45% | 100% | 0% | 7% | 22% | 100% | 7.9 | 1.74x |
| lasgun | holtzman_semi | 30 | 6 | 45% | 37% | 63% | 0% | 10% | 94% | 12.0 | 2.63x |
| lasgun | holtzman_full | 30 | 6 | 45% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 50 | 6 | 65% | 100% | 0% | 0% | 67% | 100% | 3.0 | 1.00x |
| lasgun | mail | 50 | 6 | 65% | 100% | 0% | 0% | 51% | 100% | 3.8 | 1.28x |
| lasgun | medium_shield | 50 | 6 | 65% | 100% | 0% | 21% | 41% | 100% | 4.6 | 1.53x |
| lasgun | holtzman_semi | 50 | 6 | 65% | 56% | 44% | 0% | 37% | 100% | 5.3 | 1.77x |
| lasgun | holtzman_full | 50 | 6 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 70 | 6 | 85% | 100% | 0% | 0% | 90% | 100% | 2.2 | 1.00x |
| lasgun | mail | 70 | 6 | 85% | 100% | 0% | 0% | 79% | 100% | 2.6 | 1.22x |
| lasgun | medium_shield | 70 | 6 | 85% | 100% | 0% | 40% | 69% | 100% | 2.9 | 1.36x |
| lasgun | holtzman_semi | 70 | 6 | 85% | 67% | 33% | 0% | 64% | 100% | 3.2 | 1.49x |
| lasgun | holtzman_full | 70 | 6 | 85% | 0% | 100% | 0% | 0% | 0% | - | - |

## Circumvent Shield cost: weapon CS + 2

| weapon | target | skill | cs_cost | hit_rate | wound_per_hit | shield_blocked | circumvent_rate | incap_by_r3 | incap_ever | mean_rounds | shield_slowdown |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bodkin | none | 30 | 4 | 26% | 100% | 0% | 0% | 9% | 86% | 13.9 | 1.00x |
| bodkin | mail | 30 | 4 | 26% | 73% | 0% | 0% | 4% | 66% | 16.1 | 1.16x |
| bodkin | medium_shield | 30 | 4 | 26% | 12% | 88% | 12% | 3% | 29% | 15.3 | 1.10x |
| bodkin | holtzman_semi | 30 | 4 | 26% | 60% | 40% | 0% | 5% | 70% | 15.6 | 1.12x |
| bodkin | holtzman_full | 30 | 4 | 26% | 12% | 88% | 12% | 3% | 29% | 15.3 | 1.10x |
| bodkin | none | 50 | 4 | 38% | 100% | 0% | 0% | 17% | 99% | 9.8 | 1.00x |
| bodkin | mail | 50 | 4 | 38% | 86% | 0% | 0% | 12% | 98% | 11.6 | 1.18x |
| bodkin | medium_shield | 50 | 4 | 38% | 35% | 65% | 35% | 9% | 77% | 13.8 | 1.41x |
| bodkin | holtzman_semi | 50 | 4 | 38% | 80% | 20% | 0% | 14% | 99% | 10.1 | 1.03x |
| bodkin | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 9% | 76% | 14.0 | 1.42x |
| bodkin | none | 70 | 4 | 46% | 100% | 0% | 0% | 24% | 100% | 7.4 | 1.00x |
| bodkin | mail | 70 | 4 | 46% | 93% | 0% | 0% | 18% | 100% | 8.3 | 1.12x |
| bodkin | medium_shield | 70 | 4 | 46% | 62% | 38% | 62% | 18% | 99% | 9.8 | 1.32x |
| bodkin | holtzman_semi | 70 | 4 | 46% | 89% | 11% | 0% | 23% | 100% | 7.2 | 0.97x |
| bodkin | holtzman_full | 70 | 4 | 46% | 61% | 39% | 61% | 17% | 99% | 9.9 | 1.34x |
| kindjal | none | 30 | 4 | 26% | 100% | 0% | 0% | 11% | 94% | 12.5 | 1.00x |
| kindjal | mail | 30 | 4 | 26% | 73% | 0% | 0% | 6% | 78% | 15.4 | 1.23x |
| kindjal | medium_shield | 30 | 4 | 26% | 12% | 88% | 12% | 4% | 33% | 14.9 | 1.19x |
| kindjal | holtzman_semi | 30 | 4 | 26% | 60% | 40% | 0% | 7% | 78% | 14.5 | 1.16x |
| kindjal | holtzman_full | 30 | 4 | 26% | 11% | 89% | 11% | 3% | 33% | 15.0 | 1.20x |
| kindjal | none | 50 | 4 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.00x |
| kindjal | mail | 50 | 4 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.21x |
| kindjal | medium_shield | 50 | 4 | 38% | 47% | 53% | 35% | 11% | 86% | 13.0 | 1.55x |
| kindjal | holtzman_semi | 50 | 4 | 38% | 80% | 20% | 0% | 18% | 99% | 9.1 | 1.08x |
| kindjal | holtzman_full | 50 | 4 | 38% | 35% | 65% | 35% | 11% | 82% | 13.2 | 1.57x |
| kindjal | none | 70 | 4 | 46% | 100% | 0% | 0% | 28% | 100% | 6.4 | 1.00x |
| kindjal | mail | 70 | 4 | 46% | 93% | 0% | 0% | 22% | 100% | 7.2 | 1.12x |
| kindjal | medium_shield | 70 | 4 | 46% | 68% | 32% | 62% | 22% | 100% | 8.5 | 1.34x |
| kindjal | holtzman_semi | 70 | 4 | 46% | 89% | 11% | 0% | 28% | 100% | 6.4 | 1.00x |
| kindjal | holtzman_full | 70 | 4 | 46% | 62% | 38% | 62% | 21% | 99% | 8.8 | 1.38x |
| rapier | none | 30 | 4 | 26% | 100% | 0% | 0% | 12% | 94% | 12.4 | 1.00x |
| rapier | mail | 30 | 4 | 26% | 73% | 0% | 0% | 6% | 78% | 15.6 | 1.25x |
| rapier | medium_shield | 30 | 4 | 26% | 11% | 89% | 11% | 3% | 33% | 15.1 | 1.21x |
| rapier | holtzman_semi | 30 | 4 | 26% | 60% | 40% | 0% | 7% | 79% | 14.5 | 1.17x |
| rapier | holtzman_full | 30 | 4 | 26% | 12% | 88% | 12% | 3% | 33% | 15.2 | 1.22x |
| rapier | none | 50 | 4 | 38% | 100% | 0% | 0% | 21% | 100% | 8.4 | 1.00x |
| rapier | mail | 50 | 4 | 38% | 86% | 0% | 0% | 14% | 99% | 10.1 | 1.21x |
| rapier | medium_shield | 50 | 4 | 38% | 47% | 53% | 35% | 11% | 86% | 13.0 | 1.56x |
| rapier | holtzman_semi | 50 | 4 | 38% | 80% | 20% | 0% | 18% | 99% | 9.0 | 1.08x |
| rapier | holtzman_full | 50 | 4 | 38% | 34% | 66% | 34% | 11% | 81% | 13.4 | 1.60x |
| rapier | none | 70 | 4 | 46% | 100% | 0% | 0% | 29% | 100% | 6.4 | 1.00x |
| rapier | mail | 70 | 4 | 46% | 93% | 0% | 0% | 21% | 100% | 7.2 | 1.13x |
| rapier | medium_shield | 70 | 4 | 46% | 68% | 32% | 62% | 21% | 99% | 8.6 | 1.35x |
| rapier | holtzman_semi | 70 | 4 | 46% | 89% | 11% | 0% | 27% | 100% | 6.4 | 1.01x |
| rapier | holtzman_full | 70 | 4 | 46% | 62% | 38% | 62% | 21% | 99% | 8.7 | 1.37x |
| broadsword | none | 30 | 5 | 26% | 100% | 0% | 0% | 17% | 99% | 10.0 | 1.00x |
| broadsword | mail | 30 | 5 | 26% | 59% | 0% | 0% | 5% | 80% | 15.6 | 1.56x |
| broadsword | medium_shield | 30 | 5 | 26% | 11% | 89% | 8% | 4% | 32% | 14.9 | 1.49x |
| broadsword | holtzman_semi | 30 | 5 | 26% | 38% | 62% | 0% | 5% | 63% | 15.8 | 1.58x |
| broadsword | holtzman_full | 30 | 5 | 26% | 8% | 92% | 8% | 3% | 27% | 14.9 | 1.49x |
| broadsword | none | 50 | 5 | 38% | 100% | 0% | 0% | 29% | 100% | 6.5 | 1.00x |
| broadsword | mail | 50 | 5 | 38% | 79% | 0% | 0% | 16% | 100% | 9.0 | 1.39x |
| broadsword | medium_shield | 50 | 5 | 38% | 41% | 59% | 10% | 10% | 80% | 13.5 | 2.08x |
| broadsword | holtzman_semi | 50 | 5 | 38% | 68% | 32% | 0% | 20% | 99% | 8.9 | 1.37x |
| broadsword | holtzman_full | 50 | 5 | 38% | 10% | 90% | 10% | 6% | 51% | 14.2 | 2.18x |
| broadsword | none | 70 | 5 | 46% | 100% | 0% | 0% | 38% | 100% | 5.0 | 1.00x |
| broadsword | mail | 70 | 5 | 46% | 88% | 0% | 0% | 27% | 100% | 6.2 | 1.24x |
| broadsword | medium_shield | 70 | 5 | 46% | 63% | 37% | 47% | 24% | 100% | 8.0 | 1.59x |
| broadsword | holtzman_semi | 70 | 5 | 46% | 82% | 18% | 0% | 33% | 100% | 5.9 | 1.17x |
| broadsword | holtzman_full | 70 | 5 | 46% | 46% | 54% | 46% | 21% | 99% | 9.2 | 1.83x |
| longsword_2h | none | 30 | 7 | 26% | 100% | 0% | 0% | 20% | 99% | 9.2 | 1.00x |
| longsword_2h | mail | 30 | 7 | 26% | 58% | 0% | 0% | 5% | 82% | 15.2 | 1.66x |
| longsword_2h | medium_shield | 30 | 7 | 26% | 100% | 0% | 0% | 5% | 66% | 15.7 | 1.71x |
| longsword_2h | holtzman_semi | 30 | 7 | 26% | 35% | 65% | 0% | 4% | 60% | 16.1 | 1.76x |
| longsword_2h | holtzman_full | 30 | 7 | 26% | 0% | 100% | 0% | 0% | 0% | - | - |
| longsword_2h | none | 50 | 7 | 38% | 100% | 0% | 0% | 33% | 100% | 5.8 | 1.00x |
| longsword_2h | mail | 50 | 7 | 38% | 76% | 0% | 0% | 16% | 100% | 9.2 | 1.57x |
| longsword_2h | medium_shield | 50 | 7 | 38% | 100% | 0% | 5% | 14% | 97% | 11.4 | 1.96x |
| longsword_2h | holtzman_semi | 50 | 7 | 38% | 38% | 62% | 0% | 8% | 88% | 13.4 | 2.30x |
| longsword_2h | holtzman_full | 50 | 7 | 38% | 5% | 95% | 5% | 3% | 29% | 15.0 | 2.57x |
| longsword_2h | none | 70 | 7 | 46% | 100% | 0% | 0% | 43% | 100% | 4.6 | 1.00x |
| longsword_2h | mail | 70 | 7 | 46% | 86% | 0% | 0% | 28% | 100% | 6.1 | 1.32x |
| longsword_2h | medium_shield | 70 | 7 | 46% | 100% | 0% | 9% | 20% | 100% | 8.6 | 1.85x |
| longsword_2h | holtzman_semi | 70 | 7 | 46% | 63% | 37% | 0% | 25% | 100% | 7.3 | 1.57x |
| longsword_2h | holtzman_full | 70 | 7 | 46% | 9% | 91% | 9% | 4% | 47% | 15.1 | 3.24x |
| lasgun | none | 30 | 7 | 45% | 100% | 0% | 0% | 43% | 100% | 4.5 | 1.00x |
| lasgun | mail | 30 | 7 | 45% | 100% | 0% | 0% | 26% | 100% | 6.4 | 1.41x |
| lasgun | medium_shield | 30 | 7 | 45% | 100% | 0% | 4% | 22% | 100% | 8.0 | 1.76x |
| lasgun | holtzman_semi | 30 | 7 | 45% | 37% | 63% | 0% | 11% | 95% | 11.9 | 2.62x |
| lasgun | holtzman_full | 30 | 7 | 45% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 50 | 7 | 65% | 100% | 0% | 0% | 68% | 100% | 3.0 | 1.00x |
| lasgun | mail | 50 | 7 | 65% | 100% | 0% | 0% | 51% | 100% | 3.8 | 1.29x |
| lasgun | medium_shield | 50 | 7 | 65% | 100% | 0% | 6% | 39% | 100% | 4.8 | 1.62x |
| lasgun | holtzman_semi | 50 | 7 | 65% | 56% | 44% | 0% | 36% | 100% | 5.4 | 1.80x |
| lasgun | holtzman_full | 50 | 7 | 65% | 0% | 100% | 0% | 0% | 0% | - | - |
| lasgun | none | 70 | 7 | 85% | 100% | 0% | 0% | 90% | 100% | 2.2 | 1.00x |
| lasgun | mail | 70 | 7 | 85% | 100% | 0% | 0% | 79% | 100% | 2.6 | 1.21x |
| lasgun | medium_shield | 70 | 7 | 85% | 100% | 0% | 28% | 66% | 100% | 3.0 | 1.39x |
| lasgun | holtzman_semi | 70 | 7 | 85% | 67% | 33% | 0% | 65% | 100% | 3.2 | 1.47x |
| lasgun | holtzman_full | 70 | 7 | 85% | 0% | 100% | 0% | 0% | 0% | - | - |

## Holtzman full shield, slowdown by CS cost

| weapon | skill | CS+0 | CS+1 | CS+2 |
|---|---|---|---|---|
| bodkin | 30 | 1.08x (56%) | 1.09x (29%) | 1.10x (29%) |
| bodkin | 50 | 1.18x (96%) | 1.28x (91%) | 1.42x (76%) |
| bodkin | 70 | 1.10x (100%) | 1.19x (100%) | 1.34x (99%) |
| kindjal | 30 | 1.18x (65%) | 1.22x (33%) | 1.20x (33%) |
| kindjal | 50 | 1.21x (99%) | 1.40x (94%) | 1.57x (82%) |
| kindjal | 70 | 1.11x (100%) | 1.22x (100%) | 1.38x (99%) |
| rapier | 30 | 1.18x (65%) | 1.18x (33%) | 1.22x (33%) |
| rapier | 50 | 1.22x (98%) | 1.39x (94%) | 1.60x (81%) |
| rapier | 70 | 1.10x (100%) | 1.21x (100%) | 1.37x (99%) |
| broadsword | 30 | 1.46x (38%) | 1.50x (39%) | 1.49x (27%) |
| broadsword | 50 | 1.54x (98%) | 1.85x (88%) | 2.18x (51%) |
| broadsword | 70 | 1.25x (100%) | 1.46x (100%) | 1.83x (99%) |
| longsword_2h | 30 | 1.65x (29%) | 1.69x (12%) | never |
| longsword_2h | 50 | 2.40x (53%) | 2.49x (41%) | 2.57x (29%) |
| longsword_2h | 70 | 1.87x (99%) | 2.44x (92%) | 3.24x (47%) |
| lasgun | 30 | never | never | never |
| lasgun | 50 | never | never | never |
| lasgun | 70 | never | never | never |
