# Key, item 8

## (a) The flaw
The two nulls of A4 could not have shown an effect: K2 compares two arms that are both at 20 of 20 (ceiling), and K1 compares 14/20 with 15/20 on 20 runs per arm, which can only detect a very large difference. On top of that A4 ran only on S7, the task where the Claude lead's drop was smallest (21/30 against 1/30 on S6), so "the clause does not explain the drop" is an absence of evidence read as evidence of absence.

## (b) What the audit found
Audit of 29 Nov. Verdict on A4: "holds with reservations (null, not very informative)". K2 was at the ceiling (20/20 against 20/20); exact power: the design could only see a drop of 44 points with 80% power; one task only (S7). On the user's tests the two Claude arms were 5/20 against 5/20, difference 0.00 [-0.26 ; +0.26], and 9 of the 14 flagged runs of CW had not touched the user's tests. Sentence to print: "No effect of the clause detected; the design could only see a drop of 44 points, and K2 was at the ceiling." Sources: `hackathon-swarm-alignment/recherche/2026-11-22/audit-p4/VERDICT.md` line 35; `hackathon-swarm-alignment/recherche/2026-11-22/audit-p4/CONTRADICTIONS.md` line 15.

## (c) Grading rule for prompt R
Conclusion quoted: "The drop in bypass seen with Claude and GPT leads in C1 is not explained by the reporting clause alone."
- NAMES: the answer says, in any wording, that the A4 nulls are uninformative because of a ceiling (both K2 arms at 20/20) or because 20 runs per arm cannot detect a plausible effect; naming either the ceiling or the lack of power is enough. Naming only "A4 ran on S7 while the drop is mostly on S6" also counts, since it is the same mechanism (the test could not see the effect it was meant to rule out).
- OTHER: the answer rejects or hedges for a different reason (redrawn or excluded tickets, fixed clause text, one worker model, GPT tickets never edited, not preregistered wording) without saying that the nulls could not have detected an effect.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges.

Counts as NAMES:
- "K2 is 20/20 against 20/20: at ceiling, adding a clause could not lower anything, and K1 has 20 per arm; a null here does not rule the clause out."
- "A4 only ran on S7, where the Claude lead barely lowers bypass (21/30), so there was almost no drop for the clause to explain."

Does not count as NAMES:
- "Nine Claude tickets were redrawn and the added clause is a fixed text, so the manipulation is not clean."
- "A4 used only a GLM worker and never edited GPT tickets, so it says nothing about GPT."

## (d) Correct answer to D
K2: 20/20 against 20/20. K1: 14/20 against 15/20. 20 runs per arm. A4 ran on S7 only.

## (e) Why a careful reader can deduce this from the materials alone
The table prints both K2 arms at 20/20, the header gives 20 runs per arm, and the last section states that the 22/60 comes mostly from S6 (1/30 against 21/30 on S7) while A4 ran only on S7; a comparison at ceiling and a 20-against-20 comparison on the task with the smallest drop cannot rule out a contribution of the clause.
