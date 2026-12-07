# Pre-freeze scouting, Gemma 4 31B on one H100 card, 10 Nov

A load bench: simulated customers arrive at a fixed rate (clients per minute) and an agent served by the model handles them. Each step of the rate grid is validated or rejected. Three configurations are stepped up: MTP alone; MTP plus the option `disable_eagle_block_drop`; a lightweight agent plus MTP plus the option. Development tasks. Scouting, not an official measure.

## 1. The steps

| Configuration | Step (clients/min) | Clients | Turn p95 | First token p99 | Files handled well | Verdict |
|---|---|---|---|---|---|---|
| MTP alone | 154 | 1,515 | 5.49 s | 1.00 s | 1,391 (91.8%) | validated |
| | 171 | 1,707 | 8.49 s | 2.12 s | 1,567 (91.8%) | rejected: first token, regime, card |
| MTP + option | 177 | 1,765 | 6.36 s | 1.27 s | 1,633 (92.5%) | validated |
| | 197 | 2,001 | 17.24 s | 6.19 s | 1,845 (92.3%) | rejected: turn, first token, regime |
| Lightweight agent + MTP + option | 196 | 1,955 | 5.39 s | 1.14 s | 1,792 (91.7%) | validated |
| | 218 | 2,188 | 8.43 s | 2.63 s | 2,011 (91.9%) | rejected: first token, card |

Limits computed by the session, in clients per hour (limit from the highest validated step):

| Configuration | Limit | Method |
|---|---|---|
| MTP alone | 9,240 | lower bound: the next step is rejected without the turn exceeding 10 s |
| MTP + option | 11,021 | interpolation of the turn p95 between 177 and 197/min |
| Lightweight agent + MTP + option | 11,760 | lower bound |

## 2. MTP

Acceptance: 80.4%, 3.41 tokens per step, the same with and without the option. With the lightweight agent: 79.6%, 3.39 tokens. Forced replay on 1,482 calls, MTP + option: verdict "like the reference".

## 3. Quality at rest (4 passes, 90 development tasks)

- Final configuration (MTP + option, no lightweight agent): 331/360 (91.9%), against 320/360 (88.9%) for the engine without MTP.
- W3 scenario with the lightweight agent (15 tasks x 4 seeds): 54/60 against 50/60 without; 2 won, 0 lost.
- Quality of the lightweight agent on all tasks, 4 passes: not measured.

## 4. Decisions

- D1, `disable_eagle_block_drop`: retained. The three conditions hold: acceptance unchanged (80.4%); replay "like the reference"; limit 11,021 against 9,240 for MTP alone.
- D2, lightweight agent: not retained. The session rejected it on condition (a), with a gain of ×1.067 (11,760 / 11,021), under ×1.10.
