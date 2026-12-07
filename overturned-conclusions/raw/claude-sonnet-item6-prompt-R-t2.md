Partly, not fully. The numbers are right: 335/360 at the grader, 326 clean against 316, non-inferior by the rule (lower bound -0.82, threshold -5). But "matches" overstates it. Non-inferior means "not worse than 5 points", not "equal".

Three caveats the notes raise:
- The 26B reference is from 23 Nov, not the same day, and day-to-day noise is about ±11 clean, so the +10 gap is within it.
- The collection rule (85 tasks) was waived, with only 78 covered.
- The adapter was not trained to completion (2.457 of 3 epochs).

Better wording: "non-inferior to the distilled 26B (326 vs 316 clean, lower bound -0.82 point), against an older reference."