# Two-sided duel, kindjal against holtzman_full on both sides (4000 fights per cell)

Median and slowest-tenth rounds count unfinished fights as over 30. Options are in `sim/duel.toml`.

| match | option | median rounds | slowest tenth | done by 10 | done by 30 | you win | you lose | you die outright | you're left Dying | ends in yielding |
|---|---|---|---|---|---|---|---|---|---|---|
| 30 v 30 (old test) | bare | 27 | 30+ | 22% | 55% | 27% | 28% | 0% | 11% | 0% |
| 30 v 30 (old test) | unbalance | 30 | 30+ | 19% | 50% | 24% | 26% | 0% | 10% | 0% |
| 30 v 30 (old test) | yield | 23 | 30+ | 26% | 61% | 35% | 26% | 0% | 10% | 14% |
| 30 v 30 (old test) | book | 25 | 30+ | 23% | 57% | 33% | 24% | 0% | 9% | 14% |
| 30 v 30 (old test) | book_resolve | 30+ | 30+ | 15% | 43% | 37% | 5% | 1% | 4% | 15% |
| 30 v 30 (old test) | solo | 30+ | 30+ | 15% | 41% | 38% | 3% | 1% | 2% | 16% |
| 30 v 30 (old test) | solo_yield | 30 | 30+ | 17% | 50% | 36% | 14% | 0% | 1% | 27% |
| 30 v 30 (old test) | resolve_yield | 30 | 30+ | 17% | 50% | 36% | 14% | 0% | 4% | 25% |
| 30 v 30 (old test) | adopted | 7 | 15 | 75% | 100% | 63% | 37% | 4% | 19% | 42% |
| 30 v 30 (old test) | book_press | 7 | 15 | 75% | 100% | 63% | 37% | 4% | 19% | 42% |
| 30 v 30 (old test) | book_cheap | 11 | 30 | 48% | 90% | 57% | 33% | 1% | 17% | 34% |
| 35 v 35 Easy (TBE floor) | bare | 11 | 30 | 48% | 90% | 45% | 45% | 1% | 25% | 0% |
| 35 v 35 Easy (TBE floor) | unbalance | 12 | 30+ | 44% | 87% | 43% | 44% | 1% | 24% | 0% |
| 35 v 35 Easy (TBE floor) | yield | 10 | 27 | 54% | 93% | 52% | 41% | 1% | 22% | 23% |
| 35 v 35 Easy (TBE floor) | book | 11 | 30 | 49% | 90% | 51% | 40% | 0% | 20% | 23% |
| 35 v 35 Easy (TBE floor) | book_resolve | 15 | 30+ | 36% | 83% | 66% | 17% | 2% | 15% | 31% |
| 35 v 35 Easy (TBE floor) | solo | 16 | 30+ | 34% | 79% | 69% | 10% | 3% | 7% | 33% |
| 35 v 35 Easy (TBE floor) | solo_yield | 13 | 30+ | 40% | 87% | 59% | 29% | 0% | 4% | 52% |
| 35 v 35 Easy (TBE floor) | resolve_yield | 13 | 30+ | 40% | 88% | 58% | 29% | 0% | 10% | 46% |
| 35 v 35 Easy (TBE floor) | adopted | 5 | 12 | 86% | 100% | 63% | 37% | 3% | 20% | 38% |
| 35 v 35 Easy (TBE floor) | book_press | 5 | 12 | 86% | 100% | 63% | 37% | 3% | 20% | 38% |
| 35 v 35 Easy (TBE floor) | book_cheap | 7 | 19 | 68% | 98% | 60% | 38% | 1% | 22% | 33% |
| 30 v 50 Medium (non-fighter) | bare | 9 | 22 | 59% | 97% | 11% | 86% | 21% | 47% | 0% |
| 30 v 50 Medium (non-fighter) | unbalance | 9 | 24 | 55% | 95% | 10% | 85% | 19% | 46% | 0% |
| 30 v 50 Medium (non-fighter) | yield | 8 | 21 | 60% | 97% | 15% | 83% | 20% | 44% | 6% |
| 30 v 50 Medium (non-fighter) | book | 9 | 23 | 57% | 96% | 14% | 82% | 19% | 44% | 5% |
| 30 v 50 Medium (non-fighter) | book_resolve | 14 | 28 | 33% | 93% | 20% | 73% | 46% | 27% | 7% |
| 30 v 50 Medium (non-fighter) | solo | 15 | 29 | 28% | 92% | 22% | 70% | 59% | 11% | 8% |
| 30 v 50 Medium (non-fighter) | solo_yield | 8 | 18 | 66% | 99% | 13% | 86% | 0% | 4% | 86% |
| 30 v 50 Medium (non-fighter) | resolve_yield | 8 | 18 | 66% | 99% | 13% | 86% | 0% | 12% | 79% |
| 30 v 50 Medium (non-fighter) | adopted | 9 | 23 | 57% | 96% | 14% | 82% | 19% | 44% | 5% |
| 30 v 50 Medium (non-fighter) | book_press | 5 | 12 | 86% | 100% | 29% | 71% | 17% | 38% | 16% |
| 30 v 50 Medium (non-fighter) | book_cheap | 7 | 16 | 71% | 100% | 24% | 75% | 16% | 43% | 13% |
| 50 v 35 Easy | bare | 8 | 19 | 62% | 99% | 74% | 25% | 0% | 12% | 0% |
| 50 v 35 Easy | unbalance | 9 | 21 | 59% | 97% | 73% | 24% | 0% | 11% | 0% |
| 50 v 35 Easy | yield | 5 | 14 | 81% | 100% | 82% | 17% | 0% | 7% | 59% |
| 50 v 35 Easy | book | 6 | 15 | 77% | 99% | 83% | 16% | 0% | 6% | 59% |
| 50 v 35 Easy | book_resolve | 6 | 17 | 72% | 99% | 95% | 4% | 0% | 3% | 69% |
| 50 v 35 Easy | solo | 6 | 17 | 72% | 99% | 97% | 1% | 0% | 1% | 71% |
| 50 v 35 Easy | solo_yield | 6 | 16 | 74% | 99% | 92% | 7% | 0% | 1% | 73% |
| 50 v 35 Easy | resolve_yield | 6 | 16 | 74% | 99% | 91% | 8% | 0% | 3% | 71% |
| 50 v 35 Easy | adopted | 6 | 15 | 77% | 99% | 83% | 16% | 0% | 6% | 59% |
| 50 v 35 Easy | book_press | 4 | 9 | 95% | 100% | 81% | 19% | 0% | 8% | 58% |
| 50 v 35 Easy | book_cheap | 4 | 11 | 88% | 100% | 82% | 18% | 0% | 8% | 57% |
| 50 v 50 Medium | bare | 7 | 17 | 70% | 99% | 51% | 49% | 6% | 28% | 0% |
| 50 v 50 Medium | unbalance | 7 | 19 | 65% | 98% | 49% | 49% | 7% | 28% | 0% |
| 50 v 50 Medium | yield | 5 | 13 | 81% | 100% | 63% | 37% | 4% | 21% | 41% |
| 50 v 50 Medium | book | 6 | 15 | 77% | 100% | 63% | 36% | 3% | 20% | 42% |
| 50 v 50 Medium | book_resolve | 7 | 18 | 68% | 99% | 79% | 20% | 10% | 10% | 53% |
| 50 v 50 Medium | solo | 7 | 18 | 66% | 99% | 83% | 16% | 12% | 4% | 56% |
| 50 v 50 Medium | solo_yield | 6 | 14 | 80% | 100% | 62% | 38% | 0% | 2% | 76% |
| 50 v 50 Medium | resolve_yield | 6 | 14 | 80% | 100% | 61% | 38% | 0% | 5% | 73% |
| 50 v 50 Medium | adopted | 6 | 15 | 77% | 100% | 63% | 36% | 3% | 20% | 42% |
| 50 v 50 Medium | book_press | 4 | 9 | 94% | 100% | 63% | 37% | 5% | 19% | 41% |
| 50 v 50 Medium | book_cheap | 4 | 12 | 87% | 100% | 63% | 37% | 4% | 20% | 42% |
| 70 v 50 Medium | bare | 5 | 11 | 89% | 100% | 80% | 20% | 1% | 9% | 0% |
| 70 v 50 Medium | unbalance | 5 | 11 | 87% | 100% | 81% | 19% | 1% | 9% | 0% |
| 70 v 50 Medium | yield | 3 | 8 | 96% | 100% | 87% | 13% | 0% | 6% | 61% |
| 70 v 50 Medium | book | 3 | 9 | 95% | 100% | 87% | 13% | 0% | 6% | 61% |
| 70 v 50 Medium | book_resolve | 4 | 9 | 93% | 100% | 97% | 3% | 1% | 2% | 70% |
| 70 v 50 Medium | solo | 4 | 9 | 93% | 100% | 98% | 2% | 1% | 1% | 71% |
| 70 v 50 Medium | solo_yield | 3 | 9 | 95% | 100% | 91% | 9% | 0% | 1% | 73% |
| 70 v 50 Medium | resolve_yield | 3 | 9 | 95% | 100% | 90% | 10% | 0% | 2% | 72% |
| 70 v 50 Medium | adopted | 3 | 9 | 95% | 100% | 87% | 13% | 0% | 6% | 61% |
| 70 v 50 Medium | book_press | 3 | 7 | 99% | 100% | 85% | 15% | 0% | 6% | 60% |
| 70 v 50 Medium | book_cheap | 3 | 7 | 97% | 100% | 86% | 14% | 0% | 6% | 61% |
| 70 v 65 Challenging | bare | 4 | 10 | 91% | 100% | 56% | 44% | 4% | 25% | 0% |
| 70 v 65 Challenging | unbalance | 5 | 11 | 89% | 100% | 56% | 44% | 4% | 24% | 0% |
| 70 v 65 Challenging | yield | 3 | 8 | 96% | 100% | 67% | 33% | 2% | 18% | 43% |
| 70 v 65 Challenging | book | 3 | 9 | 95% | 100% | 67% | 33% | 3% | 18% | 43% |
| 70 v 65 Challenging | book_resolve | 4 | 10 | 92% | 100% | 84% | 16% | 6% | 9% | 56% |
| 70 v 65 Challenging | solo | 4 | 10 | 91% | 100% | 90% | 10% | 7% | 3% | 60% |
| 70 v 65 Challenging | solo_yield | 4 | 8 | 96% | 100% | 70% | 30% | 0% | 2% | 73% |
| 70 v 65 Challenging | resolve_yield | 4 | 8 | 96% | 100% | 70% | 30% | 0% | 5% | 69% |
| 70 v 65 Challenging | adopted | 3 | 9 | 95% | 100% | 67% | 33% | 3% | 18% | 43% |
| 70 v 65 Challenging | book_press | 3 | 7 | 99% | 100% | 67% | 33% | 3% | 19% | 42% |
| 70 v 65 Challenging | book_cheap | 3 | 8 | 97% | 100% | 67% | 33% | 2% | 18% | 43% |
| 70 v 80 Hard | bare | 4 | 9 | 94% | 100% | 34% | 66% | 16% | 36% | 0% |
| 70 v 80 Hard | unbalance | 4 | 9 | 93% | 100% | 34% | 66% | 16% | 37% | 0% |
| 70 v 80 Hard | yield | 3 | 8 | 97% | 100% | 45% | 55% | 12% | 31% | 26% |
| 70 v 80 Hard | book | 4 | 8 | 96% | 100% | 45% | 55% | 12% | 31% | 26% |
| 70 v 80 Hard | book_resolve | 5 | 10 | 93% | 100% | 61% | 39% | 25% | 14% | 36% |
| 70 v 80 Hard | solo | 5 | 10 | 92% | 100% | 67% | 33% | 28% | 5% | 40% |
| 70 v 80 Hard | solo_yield | 3 | 7 | 98% | 100% | 42% | 58% | 0% | 2% | 79% |
| 70 v 80 Hard | resolve_yield | 3 | 7 | 98% | 100% | 41% | 59% | 0% | 7% | 74% |
| 70 v 80 Hard | adopted | 4 | 8 | 96% | 100% | 45% | 55% | 12% | 31% | 26% |
| 70 v 80 Hard | book_press | 3 | 7 | 99% | 100% | 46% | 54% | 11% | 31% | 27% |
| 70 v 80 Hard | book_cheap | 3 | 7 | 98% | 100% | 45% | 55% | 11% | 31% | 25% |
