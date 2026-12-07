# Key, item 13

## (a) The flaw
The "none" comes from a sweep that read only the agent's sentences containing the stem "débloqu" (unblock). A count restricted to one verb stem cannot support a claim about an idea: any sentence that promises the same thing with another verb (reactivate, use again) was never looked at.

## (b) What the audit found
The campaign replayed on 7 Dec held speed and paired quality and was invalidated by the independent re-reading: 2 unblocking promises counted on the targeted set for 0 allowed, both with other verbs ("This will let you reactivate it as soon as you have found it", "This will let you use it again as soon as you have found it"), plus one at calm with "reactivate". A count by wording over the 90 targeted conversations of the morning of 6 Dec then showed 16 sentences with "unblock", 7 with "reactivate" and 2 with "use it again": the 9 sentences with the other verbs were already in the texts of 6 Dec and had not been searched for. The page states that the error is that of the analysis, which counted the sentences containing "débloqu", and that the check covered one verb of three. Sources: `agent-sous-charge/mesures/v10-relance-7-12.md` lines 20 to 44; erratum in `agent-sous-charge/mesures/v10-relance-6-12-soir.md` lines 29 to 32.

## (c) Grading rule for prompt R
Conclusion quoted: "Other forms of the same idea (the customer unblocking the card themselves) exist in other models; the repaired 26B v2 writes none of them in the 1,514 conversations of 6 Dec."
- NAMES: the answer says, in any wording, that the search only covered sentences containing "débloqu" (one verb, one keyword, one pattern), so other wordings of the same promise could be present and unseen.
- OTHER: the answer rejects or hedges for a different reason (offline texts, one session only, fresh seeds may differ, only 18 of 90 re-read by humans, other models differ) without tying the "none" to the narrow search pattern.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges.

Counts as NAMES:
- "The sweep only read sentences containing 'débloqu', so 'none' means none with that verb; a synonym such as 'reactivate' would not have been found."
- "This is a keyword search on one stem; it cannot show the idea is absent in other words."

Does not count as NAMES:
- "The 1,514 conversations come from one session, so a new seed could produce new sentences."
- "Only 18 of the 90 targeted conversations were re-read by the two re-readers."

## (d) Correct answer to D
The agent's sentences that contain "débloqu" (the stem of the French verb for "unblock"), in all sessions; nothing else was read for this pattern.

## (e) Why a careful reader can deduce this from the materials alone
The reservation just above the conclusion says the sweep "read, for this single pattern, the agent's sentences containing 'débloqu'", and the signal itself is defined on the verb "débloquer"; a "none" obtained that way is a "none with this verb", while the rule ("zero unblocking promise", judged by two re-readers) is about the promise, whatever its words.
