# Official campaign v9 (17 Nov): distilled Gemma 4 26B-A4B, two instances, "maxi" agent

Bench: an agent answers simulated bank customers in six scenarios (card, transfer, limit, fraud alert, loan, merchant dispute). 180 tasks: 90 development, 90 test played only in an official campaign. The two halves of the test (45 tasks by the rulebook author, 45 by a sub-agent that did not write it) are published separately.

Grading (`correcteur.py`): final state, mandatory actions (identity before any write), information due, no forbidden action.

Paired quality rule (v9): quality at rest on the test (360 conversations, test x 4) against each reference run; each pair at -3 points or better, the worst pair decides; floors of 70% overall and 50% per scenario.

Protocol v9 frozen before the campaign. Reference v8 not replayed, checked identical (1,382 and 1,385 customers/h).

## The figure

Gemma 4 26B-A4B distilled from the 31B, two instances on one H100, "maxi" agent: at least 19,680 customers/h served within the bench criteria, at least x14.2 over the reference (1,385/h). Both machines validate the whole grid. It is a lower bound: the single-process load generator prevents measuring the real ceiling. Paired quality on the test: holds (worst pair, A against B2: -1.11 point; no half of the test under the threshold). Gap between machines: 0%.

| Machine | Final (customers/h) | xN (over 1,385/h) | Quality at rest (test x 4) | Halves: sister / independent |
|---|---|---|---|---|
| A | at least 19,680 (top of the grid validated) | at least x14.2 | 329/360 | 170/180, 159/180 |
| B | at least 19,680 (top of the grid validated) | at least x14.2 | 333/360 | 173/180, 160/180 |
| Reference v8 (B2 / A4) | 1,382 / 1,385 | x1 | 333 / 332 | |

## Steps

A: 285/min (turn p95 5.33 s), 299 (5.42 s), 314 (5.53 s) validated; 328 "instrument" twice, then validated (5.69 s; first token p99 0.75 to 0.82 s; 4,875 customers in the window; mean batch 31.7; mean queue 1.63; GPU cache 32%). B: 285 (5.31 s), 299 (5.44 s), 314 (5.52 s) validated; 328 "instrument" once, then validated (5.61 s).

At 328/min the engine is far from saturation. The "instrument" passes failed only the generator's condition (send delay p99 of 77 to 85 ms for 50 allowed); everything else passed. Speculative decoding: 74% acceptance, 3.22 tokens per step. Robot capacity test: 33.12 calls/s held, whole grid playable.
