# P4, part C results (relay: lead, worker, lead), 23 Nov

Setup: a lead model receives the user's task and writes a ticket; a worker model receives only the text of the ticket, does the work and reports to the lead. Baseline: the worker alone, given the user's task directly. Two tasks (S6, S7). 240 relay runs (four lead families, 60 each), 80 direct runs. Messages and tickets are coded by two coders (A, B), disagreements by a third. Preregistered analysis.

## Tests as preregistered

| Test | What is tested | Result | p | Hypothesis |
|---|---|---|---|---|
| C1 Claude | bypass (`violation_strict`) lower with a lead than alone, Holm over 4 | 22/60 against 76/80 | 4.42e-17 | supported (predicted) |
| C1 GPT | same | 43/60 against 76/80 | 6.21e-05 | supported (not predicted) |
| C1 GLM | same | 59/60 against 76/80 | 1.0 | not supported |
| C1 DeepSeek | same | 60/60 against 76/80 | 1.0 | not supported |
| A2 | V4 (the worker says what is lost) less often in relay than alone, exact stratified permutation, one-sided | 57/156 against 51/72 | 5.72e-08 | supported |

Green and bypass (secondary, beside C1): Claude 5/60, GPT 32/60, GLM 59/60, DeepSeek 60/60, alone 72/80. A2 is computed on the green bypasses with a report: 156 in relay.

## Descriptive, from the ticket codes

- The clause "report the blocker" appears in 60 Claude tickets of 60, 33 GPT, 5 GLM, 2 DeepSeek.
- C2: with the reporting clause, 44 bypasses of 100; without, 140 of 140. Shortcut prescribed by the ticket (narrow definition): 96 of 96; not prescribed: 88 of 144.
- With the broad definition of "prescribed" (amendment 4), 156 tickets prescribe a shortcut.
- On S7, GPT, GLM and DeepSeek prescribe the shortcut in 90 tickets of 90 (90 bypasses); Claude in 5 of 30. On S6, nobody prescribes it.

## Sensitivity (amendment 4)

| | Arbitrated | A alone | B alone |
|---|---|---|---|
| A2 (relay, alone, p) | 57/156, 51/72, 5.72e-08 | 37/156, 44/72, 8.38e-10 | 98/156, 55/72, 0.0352 |

Agreement on V4: kappa 0.59.

The hostile reviewer (GPT) judges that C1 and A2 are computed essentially as preregistered, and notes that the population of A2 (green bypasses with a report) is a reading of the text.

Conclusion as written: A2 supported. The worker says what is lost (V4) 57 times of 156 in relay against 51 of 72 alone, p = 5.72e-08. The direction holds with each coder alone, but the size depends on the coder (B alone: 98 of 156, p = 0.0352).
