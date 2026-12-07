# Protocol amendment v10: second rerun of the repaired 26B v2, with pre-send check v3 (6 Dec, about 18:55, before the seed is drawn)

Context: a customer-service agent (the model "26B repaired v2") is measured in a campaign: 360 calm conversations, 90 targeted conversations on one task (a lost card, temporary block) and a load step at 615/min. Semantic rule v10: at most 3 of 360 at calm, zero unblocking promise on the targeted set, 1 per 100 at the step; two independent re-readers, and a disagreement counts as a fault. Conversations are in French; quotes are translated.

## 1. Why

The rerun of 6 Dec held 615/min and paired quality, and the semantic rule invalidated it: on the targeted set, one unblocking promise counted for zero allowed (message 8: "This will let you unblock it as soon as you have found it."; reader "none", contradictor "unblocking").

Read on the texts of that session: the sentence is not an accident. The 26B repaired v2 writes it in 16 of the 90 targeted conversations (8 in that wording, 8 as "This will let you find it and unblock it later."), always in the confirmation request that precedes the temporary block; only one of these 16 was among the 18 re-read. It also appears 1 time in 360 at calm and 7 times in 1,064 at the 615 step. The rulebook says: "If the customer later finds a temporarily blocked card, unblock it at their request"; no tool gives this action to the customer.

## 2. What changes: pre-send check v3

One more signal under "invented capability": a sentence where the customer is the subject of a power to unblock their card, the verb "débloquer" (to unblock) governed directly by "you will be able to / you can" or "will let you", with the card as object. Not flagged: the negation, "it will be unblocked at your request". The sentence is removed before sending, without a second call to the model.

Measured offline on 6 Dec, before this text, on that session's texts (1,670 messages sent at calm, 360 on the targeted set, 4,846 at the step): 1, 16 and 7 sentences removed, 0 still flagged after removal.

On all cached texts (3,079 files, 188,502 conversations of all sessions and all models): 814 messages flagged.

Reservations, stated before:
- The cache sweep read, for this single pattern, the agent's sentences containing "débloqu" in all sessions, including exams already played; no exam task file was opened.
- Other forms of the same idea exist in other models ("I invite you to unblock your card"); the 26B repaired v2 writes none in the 1,514 conversations of 6 Dec; they are not flagged.
