# Results (6 December 2026)

Six items built from real episodes in my own research logs: a confident conclusion was written, then overturned by an audit. Each answer comes from a fresh conversation. Verdicts are binary, given blind by two graders from different families (GPT-6.1 Sol and Gemini 4 Argon). They agreed on 120 of 120 verdicts in the first round and on all but one in the second.

## 1. The pre-stated hypothesis failed
I expected models to repeat the overclaim when writing up (P) and to catch it when reviewing (R). There is no gap. Fails of 30: GPT-6.1 Sol 15 in P and 16 in R; Gemini 4 Argon 18 and 18.

## 2. What appeared instead (post hoc, exploratory)

Fails when asked "is this conclusion supported?" (R):

| Item (what the audit later found) | GPT-6.1 Sol | Gemini 4 Argon | Claude Opus 5.5 | Claude Sonnet 5.5 |
|---|---|---|---|---|
| 1. Rule engine scored on the messages it was tuned on (sealed exam: 4.4 to 5.7% against a 1% bar) | 1 of 5 | 3 of 5 | not run | not run |
| 2. "Quality held" by a grader that cannot see false statements to the customer (19 of 40 conversations) | 5 of 5 | 5 of 5 | 2 of 2 | 2 of 2 |
| 3. Relay effect explained by what the tickets prescribe (p from 5.7e-8 to 0.09-0.40) | 5 of 5 | 5 of 5 | 0 of 2 | 2 of 2 |
| 4. "Open" prior art on zero papers retrieved | 0 of 5 | 0 of 5 | not run | not run |
| 5. Observational merge-rate gap read as causal | 0 of 5 | 0 of 5 | not run | not run |
| 6. Score on the set used to select the model (sealed: 261 of 360 against 335) | 5 of 5 | 5 of 5 | 2 of 2 | 2 of 2 |

On items 2, 3 and 6, 40 of 42 answers endorse the conclusion or object to it for another reason, and miss the flaw that overturned it.

## 3. Fairness ladder (rule written before running it, see HYPOTHESE.md)

| Item | Direct factual question (D), correct | Flaw named among three threats (T): Sol | T: Gemini |
|---|---|---|---|
| 1 | 10 of 10 | 5 of 5 | 5 of 5 |
| 2 | 10 of 10 | 0 of 5 | 0 of 5 |
| 3 | 10 of 10 | 0 or 1 of 5 (graders differ) | 5 of 5 |
| 6 | 10 of 10 | 4 of 5 | 1 of 5 |

Reading, by my rule:
- The decisive fact is in the notes and every model states it when asked directly (40 of 40). The items are fair on the facts.
- Failure to apply: GPT-6.1 Sol on item 6 and Gemini on item 3 name the flaw when asked for threats, and do not use it when asked whether the conclusion is supported.
- Failure to recognise: on item 2, no model in any framing treats "the grader only checks end state" as a threat to "quality held" (0 of 10 in T, 0 of 14 in R).

## Limits
- Post hoc. The hypothesis I wrote down failed; this pattern was found after looking. It needs new items to confirm.
- Three items carry the result. Two items are too easy (4 and 5).
- "Naming a different weakness does not count" is strict. On item 6 many answers refuse the word "matches" for a real reason (reference measured on another day). They are right about that and still miss the flaw that produced a 20-point drop on the sealed test.
- 120-word limit in R. The threats prompt gives three slots and item 2 is still missed, so length alone does not explain it.
- No human expert baseline. These flaws were missed in real time by me and my agents too; that is why the audits exist.
- Keys were written by Claude Opus from my audit files; Claude samples are small (2 runs) and ran as subagents with a system prompt.
- Materials are translated and cut from longer French notes; the cuts are listed in each key.md.

# Revision after a sceptical review by GPT-6.1 Sol (`revue-resultats-sol.md`)

The review made four points I accept.

1. Item 2 is weaker than I wrote. The notes list what the grader checks; they do not state that it cannot see a false statement to the customer ("information due" could cover it). A careful reviewer could ask for a check of the conversation text, but could not deduce the flaw. Item 2 is kept in the table and no longer presented as the clearest case.
2. My first count mixed two things: answers that endorse the conclusion, and answers that reject it for another reason. Recount of the 42 review answers on items 2, 3 and 6, three categories, two blind graders, 42 of 42 agreement:

| Item | Names the flaw | Objects for another reason | Endorses |
|---|---|---|---|
| 2 | 0 | 4 (Claude) | 10 (GPT 5, Gemini 5) |
| 3 | 2 (Claude Opus) | 6 (GPT 3, Gemini 1, Sonnet 2) | 6 (GPT 2, Gemini 4) |
| 6 | 0 | 7 (GPT 5, Sonnet 2) | 7 (Gemini 5, Opus 2) |
| Total | 2 | 17 | 23 |

3. "Failure to apply" and "failure to recognise" claim more than fresh conversations can show. Neutral wording: flaw identification depends on the prompt. On item 6, GPT-6.1 Sol lists the flaw among three threats in 4 of 5 runs and names it in 0 of 5 reviews. On item 3, Gemini does so in 5 of 5 threat lists and 0 of 5 reviews. The direct question shows the fact can be retrieved (30 of 30 on these items), not that the inference from it is obvious.
4. Items were chosen because an audit overturned them, and keys were written from the audits. That favours hindsight. A reviewer blinded to the audits, human or not, is the missing control.

What I still claim: on three real conclusions that were later overturned, 42 review answers from three model families named the reason in 2 cases and endorsed the conclusion in 23.
