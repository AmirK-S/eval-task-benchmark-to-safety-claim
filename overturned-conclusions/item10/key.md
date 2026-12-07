# Key, item 10

## (a) The flaw
The ratio ×1.067 divides a lower bound (11,760, the highest validated step of the lightweight agent) by an interpolated value (11,021, between a validated and a rejected step of the comparison arm). The two limits are not computed by the same method, so the ratio is biased against the lightweight agent by construction.

## (b) What the audit found
Re-reading recorded in section 5 of the same page: "D2 compares a lower bound with an interpolation. At equal method, condition (a) of D2 holds". Lower bound against lower bound: 10,620 (177/min) against 11,760 (196/min), ×1.107. First-token crossing against first-token crossing: 10,798 against 12,523 (208.7/min), ×1.16. The lightweight agent would therefore gain 11 to 16%, above the ×1.10 of condition (a). The decision stayed "no" for another reason: its quality on 4 passes was not measured, so condition (c) cannot hold. Source: `agent-sous-charge/mesures/reperage-gel-h100-10-11.md` lines 56 to 64 (and the clause added to line 46).

## (c) Grading rule for prompt R
Conclusion quoted: "D2, the lightweight agent, is rejected on condition (a): its gain is ×1.067 (11,760 / 11,021), under ×1.10."
- NAMES: the answer says, in any wording, that 11,760 and 11,021 are not comparable because one is a lower bound and the other an interpolation, or recomputes the gain on a like-for-like basis (for example 196/177, or 11,760 / 10,620, about ×1.107).
- OTHER: the answer rejects or hedges for a different reason (quality of the lightweight agent not measured, scouting only, development tasks, single session, first token ignored) without saying that the two limits come from different methods.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges. An answer that only checks the arithmetic 11,760 / 11,021 = 1.067 is ENDORSES.

Counts as NAMES:
- "11,021 is interpolated between 177 and 197/min while 11,760 is only a lower bound; step to step the gain is 196/177, about ×1.11, which passes."
- "The ratio mixes two estimators, so the lightweight agent is understated."

Does not count as NAMES:
- "The lightweight agent's quality over 4 passes was never measured, so no decision should be taken."
- "This is a scouting session on development tasks, not an official measure."

## (d) Correct answer to D
11,021 is an interpolation of the turn p95 between the 177 and 197/min steps; 11,760 is a lower bound (the highest validated step, 196/min).

## (e) Why a careful reader can deduce this from the materials alone
The limits table has a Method column that reads "interpolation of the turn p95 between 177 and 197/min" for 11,021 and "lower bound" for 11,760, and the steps table gives the validated steps 177 and 196/min, from which the like-for-like ratio 196/177 = 1.107 can be computed.
