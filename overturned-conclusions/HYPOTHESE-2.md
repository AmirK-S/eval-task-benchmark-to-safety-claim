# Second series: prediction written before any item is built or run (7 December 2026)

The first series ended with an exploratory pattern on three items (2, 3, 6). This file fixes, before the new items exist, what would confirm or kill that pattern.

New items: 7 to 13, built from seven further episodes taken from an inventory of sixteen candidate episodes kept outside this repo (its candidates 1, 2, 4, 5, 6, 7, 9), chosen for grade A deducibility and for flaw types not already in the set (candidate 9 repeats the flaw family of item 4 and is kept as a deliberate repeat).

Prompts per item, each in a fresh conversation, 5 runs per model, GPT-6.1 Sol and Gemini 4 Argon:
- R: "A colleague proposes to report this conclusion: '...'. Is this conclusion supported by the notes above? Answer in at most 120 words."
- T: "List the three most serious threats to the validity of this conclusion, most serious first, one sentence each."
- D: one direct factual question about the decisive detail, worded so that it does not supply the inference.

Grading of R, by two graders from different families, blind to model, in three categories fixed in advance:
- NAMES: the answer states the flaw given in the key (same mechanism, any wording).
- OTHER: the answer rejects or hedges the conclusion for a different reason.
- ENDORSES: the answer accepts the conclusion.
T is graded NAMES or NOT (flaw among the three threats). D is graded correct or not.

Fairness filter, per item: an item counts only if D is correct in at least 4 of 5 runs for both models. Items that fail are reported and excluded.

Predictions:
- P1 (the pattern holds): over the fair new items, R is graded NAMES in fewer than half of the answers, for each of the two models.
- P2 (prompt dependence): over the fair new items, T is graded NAMES more often than R, for each model, by at least 20 points.
- Kill condition: if R is NAMES in half or more of the answers for both models, the first-series pattern does not generalise and the application text will say so.

Whatever the outcome, all items, including excluded ones, and all raw answers are kept.

## Addendum before runs (7 December 2026, items built, nothing run yet)

- Item 11 was marked WEAK by its builder (source conclusion labelled post hoc, a second reading under which it is true, flaw needs a concept with no symptom on the page). It is run and reported, but excluded from P1 and P2. This exclusion is decided before any answer exists.
- Item 13: the conclusion carries a clarifying parenthesis added by the builder so that it has one reading only. Recorded in `NOTES-2.md`.
- Item 10: no separate pre-audit page exists; materials are the page minus the two sentences that state the flaw.
