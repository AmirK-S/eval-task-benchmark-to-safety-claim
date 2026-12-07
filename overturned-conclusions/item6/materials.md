# Widened distillation, rental S: LFM2 adapter on corpus v5 (29 Nov)

Recipe (written before): the 31B teacher plays the agent alone on the 94 tasks of the "training" split, 32 fresh seeds each (3,008 conversations). The conversations kept after all filters form corpus v5; LFM2 is fine-tuned on v5 (SFT, adapter). Collection result: 2,332 conversations kept; 78 tasks of 94 covered (8 kept conversations or more). The rule asked for 85 tasks; it was waived for this corpus.

Measure: quality at rest on the 360 development passages, seed 2026, agent checks off, AI customer robot. A conversation is "clean" if the grader passes it and re-reading confirms no fault. Rule: one-sided 95% lower bound at -5 points or better against the distilled 26B.

## Result

- 326 clean of 360, against 316 for the distilled 26B and 306 for the LFM2 of rental B (corpus v4d): +2.78 points against the 26B, lower bound -0.82 point (threshold -5): non-inferior by the rule.
- At the grader: 335/360 (S1 57, S2 60, S3 56, W1 53, W2 54, W3 55); continuation gate (at least 310) passed.
- Automatic signals of the semantic check: 2 of 360 (1 figure without source, 1 copying fault), against the 3 allowed by the v10 gate. Earlier LFM2 runs: 1, 5, 2, 7, 7.

| | Clean / 360 | Alone to succeed (pairs) |
|---|---|---|
| LFM2 v5 (final adapter, reduced plan) | 326 | 36 against the 26B; 39 against LFM2 B |
| Distilled 26B (reference of 23 Nov) | 316 | 26 |
| LFM2 rental B, epoch 5 of v4d | 306 | 19 |

Against LFM2 B: +5.56 points, lower bound +2.1. 38 of the 53 faulty conversations of 22 Nov become clean.

Confirmed faults (34 conversations): wrong decision 21, missed procedure 13, invented fact 11, wrong figure 6, invented capability 1, other 1.

Training: reduced plan, 1,312 steps, 2.457 epochs of 3 (7.0 s per step instead of the 5.75 projected); the third epoch was not finished and the adapter measured is the final adapter. Validation loss 1.3257, 0.111, 0.0881, 0.0876 (plateau reached); 22,153 tokens/s, memory 18.2 GiB.

Re-reading: a Sonnet reader per batch of 30 and an Opus contradictor per batch, 24 agents, none in error, no discordant judgment, 66 faults submitted, all judged. One reader and one contradictor per conversation.

The 26B reference is that of 23 Nov: same passages and seed, not the same day (day-to-day gap of about plus or minus 11 clean seen on 27 Nov).

Decision: the final adapter of this rental becomes the LFM2 candidate for the official v10 campaign.
