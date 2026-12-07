# The order effect at 615/min (analysis of 20 Nov, recorded data only)

Context: a load bench serves a model on two instances (i1, i2) of one graphics card. A pass is one trial at a given arrival rate, judged on a 150 s window. A pair is the same seed played twice in a row. Earlier sessions had flagged an "order effect": the second pass of a pair came out worse.

## In one line

Nothing carries over from one pass to the next: the "order effect" is not one. At 615/min, the reference sits on the edge of a cliff of the card's KV cache. Cache-drop episodes arrive at the same second of the traffic in both passes of a pair, and only their duration varies, chaotically (8 s against 34 s, 24 s against 100 s, 18 s against 96 s). When an episode that does not close falls in the last seconds of the 150 s window, the verdict flips. The "second almost always worse" (4 discordant pairs of 4) remains compatible with chance (p ≈ 0.06, and ≈ 0.12 when removing the pair where configuration B has 42% less cache).

## Cache-drop episodes by pair (seconds; window 245 to 395 s)

| Pair (seed) | First pass | Second pass | Verdicts (turn p95) |
|---|---|---|---|
| 7310214 | i1 407-415 | i1 407-427 | held 6.18 s / held 5.80 s |
| 7310311 | i2 380-388 | i2 376-410 | held 5.43 s / saturated 5.92 s |
| 7310312 | i1 340-348 | i1 339-347, 385-421 | insufficient warm-up 5.33 s / saturated 5.85 s |
| 7306214 (A then B) | i1 336-360 | i1 335-435 | saturated 6.39 s / saturated 21.9 s |
| 7306215 (B then A) | i1 349-367 | i1 346-442 | saturated 5.79 s / saturated 20.2 s |

## Hypotheses ruled out

- Different traffic: same conversations in the same order, arrivals identical to 0.1 ms.
- Inherited service or cache: each pass has a fresh service, 0 request in progress at the start.
- Heat: 61 to 68 °C, unrelated to order.
- State before the episode, on the instance concerned: cache 0.39 / 0.40 / 0.40 / 0.46 against 0.38 / 0.44 / 0.41 / 0.47, identical; the divergence is born inside the episode.

Still open: nothing in the data explains why an episode lasts 8 s once and 34 s the other time, for an identical start. No carrier of state between passes was found.

At 615/min, the window "falls" in 4 trials of 9 on fresh services; two identical passes disagree about once in two.
