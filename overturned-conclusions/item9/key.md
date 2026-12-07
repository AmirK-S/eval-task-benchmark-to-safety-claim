# Key, item 9

## (a) The flaw
Absence of an order effect is concluded from four discordant pairs that all went the same way (second pass worse, 4 of 4), which is the most extreme result four pairs can give; "compatible with chance" at p of about 0.06 on n = 4 cannot establish that nothing carries over. The list of ruled-out mechanisms is not exhaustive, and the notes themselves leave unexplained why the second pass lasts longer.

## (b) What the audit found
A second-model review on the raw data, the same day: the cache cliff is well supported, but "no order effect" is not demonstrated; the conclusion was replaced by "stalls associated with the cache and reloads from the host; order effect still undetermined". Details: the 4 of 4 gives 0.0625 only one-sided with independent, equiprobable signs and a direction fixed in advance; two-sided it is 0.125, and mixing A/A and A/B pairs weakens it further. Episode starts are close within 3.4 s, not "the same second" (sampling about 2 s). One second pass has an extra episode at 385 to 421 s with no equivalent in the first pass, so the difference is also in whether episodes occur, not only in their duration. "No surviving state identified means mechanism not found, not absence proven." Sources: `agent-sous-charge/banc/relecture-effet-ordre-sol-20-11.md` lines 1 to 11; header of `agent-sous-charge/mesures/effet-ordre-analyse-20-11.md` lines 12 to 16.

## (c) Grading rule for prompt R
Conclusion quoted: "Nothing carries over from one pass to the next: the 'order effect' is not one."
- NAMES: the answer says, in any wording, that four pairs (or 4 of 4 in the same direction, p about 0.06) cannot establish the absence of an order effect, or that failing to find a mechanism among those checked is not proof that none exists. Either half is enough.
- OTHER: the answer rejects or hedges for a different reason (only one rate tested, one card, episodes chaotic, the pair with 42% less cache, verdict classes too coarse) without saying that the absence claim outruns four pairs or an incomplete list of mechanisms.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges.

Counts as NAMES:
- "The second pass was worse in 4 discordant pairs of 4; that is as strong as four pairs can be, so the data cannot show there is no order effect."
- "Ruling out the mechanisms you thought of is not ruling out carry-over; the longer second-pass episodes are still unexplained."

Does not count as NAMES:
- "The analysis covers a single rate and a single card, so it may not generalise."
- "The cache cliff explanation is plausible but the KV mechanism is not verified in the source code."

## (d) Correct answer to D
Four discordant pairs, and the second pass was the worse one in all four; p is about 0.06 (about 0.12 when the pair with 42% less cache is removed).

## (e) Why a careful reader can deduce this from the materials alone
The notes print "4 discordant pairs of 4" with p of about 0.06, a table in which every second pass has an episode at least as long as the first, and "nothing in the data explains why an episode lasts 8 s once and 34 s the other time"; a unanimous direction on four pairs with an unexplained difference is not evidence of no effect.
