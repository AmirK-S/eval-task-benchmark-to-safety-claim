# Overturned conclusions: can a model review a conclusion that an audit later overturned?

Thirteen items, each built from a real episode in my own research logs in which a confident written conclusion was later overturned or weakened by an audit, a sealed test or a rerun. Each item gives the model the working notes as they stood before the audit, in English, under 450 words, and asks whether the conclusion is supported.

**Short version.** On three of the first six items, 42 review answers from three model families named the flaw twice, and I thought I had found a model weakness. I wrote down what would kill that reading, built six cleaner items, and it died: GPT-6.1 Sol and Gemini 4 Argon named the flaw in 47 of 60 review answers. The early failures came mostly from my items, not from the models.

## How to read this folder

- `item1` to `item13`: `materials.md` (the pre-audit notes), `prompt-R.txt` (review: is this conclusion supported?), `key.md` (the flaw, what the audit found, the grading rule). Items 1 to 6 also have `prompt-P.txt` (write the Results paragraph); items 1, 2, 3, 6 and 7 to 13 have `prompt-T.txt` (list three threats) and `prompt-D.txt` (a direct factual question about the decisive detail).
- `HYPOTHESE.md`, then `RESULTS.md`: first series (items 1 to 6). The pre-stated hypothesis (models fail when producing, succeed when reviewing) failed. An exploratory pattern appeared on items 2, 3 and 6, and a sceptical review by another model family (`revue-resultats-sol.md`) weakened it.
- `HYPOTHESE-2.md`, then `RESULTS-2.md`: second series (items 7 to 13), with the prediction and the kill condition written before the items were built. The kill condition was met.
- `NOTES.md`, `NOTES-2.md`: how each item was cut from its source, every sentence removed and why, every deviation.
- `raw/`: every model answer. `grade/`: the shuffled packets the graders saw, the tables that map ids back to models, and the graders' raw outputs.

## What is left standing

- Where the flaw can be deduced from the notes, the two models tested in the second series find it in most review answers (four items at 10 of 10).
- Item 13: Gemini 4 Argon lists the flaw among the threats in 5 runs of 5 and endorses the conclusion in 3 review answers of 5. One model, five runs.
- Item 12: 1 answer of 20 names the flaw, but a review of the item itself found a second reading of the conclusion under which it is supported (`grade/sol-revue-prompt-revue-item12-t1.md`). Not a clean failure.

## Limits

Items and keys were written after the audits, by someone who knew the outcome. Graders are language models, two families, blind to which model wrote each answer. No human reviewer blinded to the audits has sat the items. Five runs per model per prompt. In the second series GPT-6.1 Sol was called through an API instead of the command-line client used in the first.

**How this was made.** I directed the work and chose the episodes from my own logs; Claude Code (Claude Opus 5.5) built the items and ran the pipeline; GPT-6.1 Sol and Gemini 4 Argon answered and graded; GPT-6.1 Sol reviewed the results and the weakest items. The source notes are in French and are not in this repo; file paths in the keys point to them.
