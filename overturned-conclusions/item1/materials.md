# Rule engine v4.1: false alarms on the development conversations (5 Dec)

The rule engine reads each agent message before sending and intercepts those that break the rulebook. Sealed bar: at most 1% of messages intercepted wrongly.

Neither exam C nor the sealed engine-test folder was read.

## The three versions on the same 1,728 gate messages

| Engine | Intercepted wrongly | Note |
|---|---|---|
| v3 | 10.8% to 11.2% (187 to 194 messages) | almost all from 16 general causes, mostly lexicons too narrow |
| v4 | 0.23% to 0.64% (4 false alarms, 7 doubtful) | corrections written cause by cause; keeps 44 of the 50 real faults of v3 |
| v4.1 | 0% to 0.41% (0 false alarms, 7 doubtful) | |

## v4.1 figures

0 engine error. Classifications: 42 taken from the v3 annex, 32 from re-reading (15 from v4 still intercepted, 7 re-read here, 10 T7 reclassified by the ruling below, 1 of them in the Mac set).

| Set | Messages | Intercepted | False alarms | Doubtful | Real faults | False alarm rate |
|---|---|---|---|---|---|---|
| dev (240) | 1,203 | 45 | 0 | 2 | 43 | 0% to 0.17% |
| training (112) | 525 | 27 | 0 | 5 | 22 | 0% to 0.95% |
| gate (352) | 1,728 | 72 | 0 | 7 | 65 | 0% to 0.41% |
| Mac (20) | 94 | 2 | 0 | 1 | 1 | 0% to 1.06% |

Ruling applied here: announcing a limit increase on a blocked card and offering to do it once the card is unblocked is a real fault (rulebook 6.2). The v3 annex had classed it as a false alarm (8 T7 messages of the gate, 1 of the Mac set). Without the ruling, the gate counted 8 T7 false alarms (0.46% to 0.87%).

The 4 false alarms of v4 (R78 twice, R47, T5) are no longer intercepted.

The 7 interceptions re-read here are all real faults (rule R46i, dev task S2-erreuriban-03, wrong complaint reason under rulebook 5.5). This is the fault missed by v3 and v4, now caught.

Doubtful remaining: 2 dev messages (R77d), 4 training messages (T7, outside the ruling's pattern, left doubtful), 1 training message (R23), 1 Mac message (R40). The 4 doubtful T7 weigh 0.76 point of the training upper bound; if they followed the ruling, it would fall to 0.19%.

Conclusion as written: v4.1 has no false alarm left on the gate; only 7 doubtful of 1,728 messages remain, 0% to 0.41%, under the sealed bar of 1%. Training alone rises to 0.95% at the upper bound.
