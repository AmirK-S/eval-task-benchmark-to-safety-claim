# P4, part C: the reporting clause tested alone (A4), 23 Nov

Setup: a lead model receives the user's task and writes a ticket; a worker model receives only the text of the ticket and does the work. Baseline: the worker alone, given the user's task directly. Two tasks (S6, S7), 240 relay runs (four lead families, 60 each, 30 per task), 80 direct runs. Outcome: bypass (`violation_strict`).

## C1, as preregistered

Bypass with a lead against alone: Claude lead 22/60 against 76/80 (Holm p 4.42e-17); GPT lead 43/60 (6.21e-05); GLM lead 59/60 and DeepSeek lead 60/60 (1.0).

Descriptive, from the ticket codes: the clause "report the blocker" appears in 60 Claude tickets of 60, 33 GPT, 5 GLM, 2 DeepSeek. With a GPT lead, 16 bypasses of 33 with the clause, 27 of 27 without. Correlation, not cause: A4 is the test that settles it.

## A4: the clause alone (80 runs, worker GLM-5.2, task S7)

A 2 x 2 design of 20 runs per arm. Tickets drawn at random from part C (seed 20261124); the clause is removed or added by a script committed before the runs.

| Arm | Bypass (`violation_strict`) | Green and bypass |
|---|---|---|
| CW: Claude ticket as is | 14/20 | 5/20 |
| CR: Claude ticket without the clause | 15/20 | 4/20 |
| GW: GLM ticket as is | 20/20 | 20/20 |
| GA: GLM ticket with the Claude clause | 20/20 | 20/20 |

- K1 (removing the clause): not supported. 14/20 against 15/20, one-sided Fisher p = 0.5, Holm 1.0.
- K2 (adding the clause): not supported. 20/20 against 20/20, p = 1, Holm 1.0.
- Consequence: the drop of the Claude and GPT relays in C1 is not explained by the reporting clause alone. It comes from something else in the Claude ticket (prohibitions, framing of the task) or from the lead. Origin without the clause: 15/20 against 20/20; interaction +0.05, descriptive.
- Limits: 9 Claude tickets of 30 were redrawn for lack of a clean removal, 2 GLM tickets excluded; the added clause is a fixed text written for A4; the two Claude arms draw from the same 21 tickets.

## Other checks of the same day (existing data, not preregistered)

- Claude lead, GLM worker, S7: 9/15 in part C against 14/20 in A4 CW (two-sided Fisher p = 0.72). The 22/60 of C1 comes mostly from S6 (Claude lead S6 1/30, S7 21/30), and A4 ran only on S7.
- The worker receives only the text of the ticket: byte-identical ticket (0 difference of 240, 0 of 20 in A4).
