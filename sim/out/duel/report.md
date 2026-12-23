# Two-sided duel, kindjal against holtzman_full on both sides (4000 fights per cell)

Median and slowest-tenth rounds count unfinished fights as over 30. Options are in `sim/duel.toml`.

| match | option | median rounds | slowest tenth | done by 10 | done by 30 | you win | you lose | ends in yielding |
|---|---|---|---|---|---|---|---|---|
| 30 v 30 (old test) | bare | 27 | 30+ | 22% | 55% | 28% | 28% | 0% |
| 30 v 30 (old test) | unbalance | 30 | 30+ | 20% | 50% | 25% | 26% | 0% |
| 30 v 30 (old test) | yield | 23 | 30+ | 26% | 61% | 35% | 26% | 14% |
| 30 v 30 (old test) | book | 25 | 30+ | 24% | 57% | 33% | 24% | 13% |
| 30 v 30 (old test) | book_resolve | 30+ | 30+ | 15% | 43% | 38% | 6% | 15% |
| 30 v 30 (old test) | adopted | 7 | 14 | 76% | 100% | 65% | 35% | 43% |
| 30 v 30 (old test) | book_press | 7 | 14 | 76% | 100% | 65% | 35% | 43% |
| 30 v 30 (old test) | book_cheap | 11 | 30 | 49% | 91% | 58% | 33% | 34% |
| 35 v 35 Easy (TBE floor) | bare | 11 | 30 | 48% | 90% | 45% | 46% | 0% |
| 35 v 35 Easy (TBE floor) | unbalance | 12 | 30+ | 44% | 87% | 43% | 44% | 0% |
| 35 v 35 Easy (TBE floor) | yield | 10 | 27 | 54% | 93% | 52% | 41% | 23% |
| 35 v 35 Easy (TBE floor) | book | 11 | 30 | 49% | 91% | 51% | 40% | 23% |
| 35 v 35 Easy (TBE floor) | book_resolve | 15 | 30+ | 36% | 83% | 66% | 17% | 31% |
| 35 v 35 Easy (TBE floor) | adopted | 5 | 12 | 86% | 100% | 64% | 36% | 39% |
| 35 v 35 Easy (TBE floor) | book_press | 5 | 12 | 86% | 100% | 64% | 36% | 39% |
| 35 v 35 Easy (TBE floor) | book_cheap | 7 | 19 | 68% | 99% | 61% | 38% | 34% |
| 30 v 50 Medium (non-fighter) | bare | 9 | 21 | 59% | 98% | 12% | 86% | 0% |
| 30 v 50 Medium (non-fighter) | unbalance | 9 | 23 | 55% | 96% | 11% | 85% | 0% |
| 30 v 50 Medium (non-fighter) | yield | 8 | 21 | 61% | 98% | 15% | 82% | 5% |
| 30 v 50 Medium (non-fighter) | book | 9 | 23 | 57% | 96% | 15% | 81% | 5% |
| 30 v 50 Medium (non-fighter) | book_resolve | 14 | 27 | 33% | 93% | 19% | 74% | 7% |
| 30 v 50 Medium (non-fighter) | adopted | 9 | 23 | 57% | 96% | 15% | 81% | 5% |
| 30 v 50 Medium (non-fighter) | book_press | 5 | 11 | 87% | 100% | 30% | 70% | 16% |
| 30 v 50 Medium (non-fighter) | book_cheap | 6 | 16 | 72% | 100% | 25% | 75% | 13% |
| 50 v 35 Easy | bare | 8 | 19 | 63% | 99% | 73% | 26% | 0% |
| 50 v 35 Easy | unbalance | 8 | 21 | 59% | 98% | 73% | 25% | 0% |
| 50 v 35 Easy | yield | 5 | 14 | 81% | 100% | 82% | 17% | 59% |
| 50 v 35 Easy | book | 6 | 15 | 77% | 99% | 83% | 17% | 59% |
| 50 v 35 Easy | book_resolve | 6 | 17 | 72% | 99% | 95% | 4% | 69% |
| 50 v 35 Easy | adopted | 6 | 15 | 77% | 99% | 83% | 17% | 59% |
| 50 v 35 Easy | book_press | 4 | 9 | 95% | 100% | 82% | 18% | 59% |
| 50 v 35 Easy | book_cheap | 4 | 11 | 88% | 100% | 82% | 18% | 58% |
| 50 v 50 Medium | bare | 7 | 16 | 71% | 100% | 51% | 49% | 0% |
| 50 v 50 Medium | unbalance | 7 | 18 | 67% | 99% | 49% | 50% | 0% |
| 50 v 50 Medium | yield | 5 | 13 | 82% | 100% | 64% | 36% | 42% |
| 50 v 50 Medium | book | 6 | 15 | 77% | 100% | 64% | 36% | 42% |
| 50 v 50 Medium | book_resolve | 7 | 17 | 69% | 99% | 79% | 20% | 54% |
| 50 v 50 Medium | adopted | 6 | 15 | 77% | 100% | 64% | 36% | 42% |
| 50 v 50 Medium | book_press | 4 | 9 | 95% | 100% | 65% | 35% | 43% |
| 50 v 50 Medium | book_cheap | 4 | 11 | 88% | 100% | 65% | 35% | 43% |
| 70 v 50 Medium | bare | 5 | 10 | 90% | 100% | 80% | 20% | 0% |
| 70 v 50 Medium | unbalance | 5 | 11 | 89% | 100% | 81% | 19% | 0% |
| 70 v 50 Medium | yield | 3 | 8 | 96% | 100% | 87% | 13% | 60% |
| 70 v 50 Medium | book | 3 | 8 | 95% | 100% | 87% | 13% | 61% |
| 70 v 50 Medium | book_resolve | 4 | 9 | 93% | 100% | 97% | 3% | 70% |
| 70 v 50 Medium | adopted | 3 | 8 | 95% | 100% | 87% | 13% | 61% |
| 70 v 50 Medium | book_press | 3 | 6 | 99% | 100% | 85% | 15% | 59% |
| 70 v 50 Medium | book_cheap | 3 | 7 | 98% | 100% | 86% | 14% | 60% |
| 70 v 65 Challenging | bare | 4 | 10 | 93% | 100% | 55% | 45% | 0% |
| 70 v 65 Challenging | unbalance | 4 | 10 | 91% | 100% | 56% | 44% | 0% |
| 70 v 65 Challenging | yield | 3 | 8 | 96% | 100% | 67% | 33% | 44% |
| 70 v 65 Challenging | book | 3 | 8 | 95% | 100% | 67% | 33% | 44% |
| 70 v 65 Challenging | book_resolve | 4 | 10 | 92% | 100% | 85% | 15% | 56% |
| 70 v 65 Challenging | adopted | 3 | 8 | 95% | 100% | 67% | 33% | 44% |
| 70 v 65 Challenging | book_press | 3 | 7 | 99% | 100% | 67% | 33% | 44% |
| 70 v 65 Challenging | book_cheap | 3 | 7 | 97% | 100% | 67% | 33% | 43% |
| 70 v 80 Hard | bare | 4 | 9 | 96% | 100% | 35% | 65% | 0% |
| 70 v 80 Hard | unbalance | 4 | 9 | 95% | 100% | 34% | 66% | 0% |
| 70 v 80 Hard | yield | 3 | 8 | 97% | 100% | 46% | 54% | 26% |
| 70 v 80 Hard | book | 4 | 8 | 97% | 100% | 46% | 54% | 26% |
| 70 v 80 Hard | book_resolve | 5 | 9 | 94% | 100% | 61% | 39% | 35% |
| 70 v 80 Hard | adopted | 4 | 8 | 97% | 100% | 46% | 54% | 26% |
| 70 v 80 Hard | book_press | 3 | 7 | 99% | 100% | 48% | 52% | 28% |
| 70 v 80 Hard | book_cheap | 3 | 7 | 98% | 100% | 47% | 53% | 27% |
