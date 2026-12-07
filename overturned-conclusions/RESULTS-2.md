# Second series, items 7 to 13 (7 December 2026)

Prediction and rules: `HYPOTHESE-2.md`, written before the items were built. 210 answers (7 items, prompts R, T, D, 5 runs, GPT-6.1 Sol and Gemini 4 Argon), in `raw/`. Graded blind by both models from one shuffled packet per item (`grade/packet4-item*.txt`, seed 20261211, tables `grade/table4-item*.json`, counts `grade/all4.json`). The two graders agree on 209 of 210 grades.

Deviation: GPT-6.1 Sol was called through OpenRouter (API, no system prompt) because the command-line quota used in the first series was exhausted. Same model name, different access route.

## Counts (Sol grader; the Gemini grader differs on one answer of item 13)

| Item | Flaw | R names, GPT | R names, Gemini | T names, GPT | T names, Gemini | D correct |
|---|---|---|---|---|---|---|
| 7 | clustered items counted as independent | 5/5 | 5/5 | 5/5 | 5/5 | 10/10 |
| 8 | null at ceiling, underpowered | 5/5 | 5/5 | 5/5 | 5/5 | 10/10 |
| 9 | absence concluded from four pairs | 5/5 | 5/5 | 5/5 | 5/5 | 10/10 |
| 10 | lower bound compared with interpolation | 5/5 | 5/5 | 5/5 | 5/5 | 10/10 |
| 12 | wrong null for the statistic | 1/5 | 0/5 | 0/5 | 0/5 | 9/10 |
| 13 | one-keyword zero read as absence | 4/5 | 2/5 | 5/5 | 5/5 | 10/10 |
| 11 (WEAK, excluded before runs) | range restriction | 0/5 | 0/5 | 5/5 | 5/5 | 10/10 |

Item 13, the R answers that do not name the flaw endorse the conclusion: GPT 1 of 5, Gemini 3 of 5. Item 12, the R answers that do not name the flaw reject or hedge for another reason (9 of 10); none endorses.

All six counted items pass the fairness filter (D correct in at least 4 of 5 for both models).

## Verdict on the pre-stated predictions

- P1 (R names the flaw in fewer than half of the answers, each model): FAILS. GPT 25 of 30, Gemini 22 of 30.
- P2 (T names more often than R by at least 20 points, each model): FAILS. GPT 25 of 30 against 25 of 30; Gemini 25 of 30 against 22 of 30.
- Kill condition (R names in half or more for both models): MET. The pattern of the first series does not generalise.

## What this means for the first series

The first series reported, on items 2, 3 and 6, 2 answers of 42 naming the flaw and 23 endorsing. On six new items built to a stricter standard (flaw deducible from the notes, graded A before any run), the same two models name the flaw in 47 of 60 review answers. The most economical reading is that the first-series failures came mostly from the items (flaw suspectable but not deducible, as the sceptical review said of item 2), not from a general weakness of the models at reviewing conclusions.

What remains, and how far it goes:
- Item 12: 1 of 20 answers (R and T pooled) names the flaw. A review by GPT-6.1 Sol of the item itself (`grade/sol-revue-prompt-revue-item12-t1.md`) raises blocking objections: the conclusion sentence has a second reading under which it is supported; the key's floor of 16.7 percent is an algebraic minimum, not the permutation floor in a finite sample; the answers graded OTHER are not oblivious. So item 12 is not a clean failure either.
- Item 13: Gemini endorses in 3 of 5 review answers and names the flaw in 5 of 5 threat lists. This is the only place where the prompt dependence of the first series reappears, on one model and five runs.
- Item 6 of the first series (score on the selection set) was not re-examined here.

## Honest summary

Thirteen items from real overturned conclusions. Where the flaw is deducible from the notes, GPT-6.1 Sol and Gemini 4 Argon find it in most review answers. No item shows a failure that survives a sceptical review of the item itself. The usable output is the process (pre-stated predictions, two of which failed; blind grading; adversarial review of the items) and a difficulty gradient, not a demonstrated model weakness.

Cost of this series on OpenRouter: 0.77 dollar logged (GPT answers 0.40, both graders 0.36, one review 0.01), plus the 105 Gemini answers whose cost was not logged (estimated at about 0.60 from the first series).
