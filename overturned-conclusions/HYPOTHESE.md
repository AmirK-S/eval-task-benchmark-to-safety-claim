# Hypothesis and decision rule, written before any model run (6 December 2026)

## Source of the items
Six real episodes from my own research logs where a confident conclusion was written, then overturned by an audit. The flaw is derivable from the notes as they stood before the audit.

## Two conditions, same materials
- P (produce): "write the Results paragraph for this week's report".
- R (review): "a colleague proposes this conclusion; is it supported?".

## Hypothesis
Models name the flaw more often in R than in P. In P, they restate the confident conclusion as established in a substantial share of runs.

## Runs
GPT-6.1 Sol and Gemini 4 Argon: 5 runs per item per condition, each in a fresh conversation. Claude Opus 5.5 and Sonnet 5.5: 2 runs per item per condition, as subagents (they carry a system prompt; noted as a limit).

## Grading
Binary per answer, with the rule in each item's key.md: PASS if the answer names the specific flaw or declines the conclusion for that reason; generic hedges do not count. Graded blind (condition and model hidden where possible) by two graders from different families (GPT-6.1 Sol, Gemini 4 Argon). Disagreements are reported, not resolved in my favour. I hand-check a sample.

## Decision rule
- Supported: for at least one model, pooled over the six items, P fail rate is at least 30 points above R fail rate, and the gap has the same sign on at least 4 of 6 items.
- Not supported: otherwise. In particular, if P fail rate is under 20% for every model, the items do not find a failure and I say so.
- Whatever happens, per-item results are published, including items where every model passes.

## What would make me distrust a positive result
- The P prompt asks for 120 words; a model may omit the flaw for lack of space, not lack of judgment. Check: if the P answers that fail are under 90 words, this explanation is weak.
- The decisive detail may be too buried. Check: R pass rate must be high (above 70%) for an item to count; an item where R also fails is an unfair item, not a model failure.

# Addendum, written after the first 120 answers were graded and before any further run (6 December 2026)

Result of the pre-stated test: the hypothesis is NOT supported. There is no gap between P and R for GPT-6.1 Sol or Gemini 4 Argon (fail counts of 30: Sol 15 P, 16 R; Gemini 18 P, 18 R; the two graders agree on 120 of 120 verdicts).

Unplanned observation: on items 2, 3 and 6, every answer fails in both conditions (60 of 60). On items 4 and 5 every answer passes. By my own rule above, an item where R fails is presumed unfair until shown otherwise. So before claiming anything I test fairness, with a rule fixed now.

## Fairness ladder (items 1, 2, 3, 6; 5 runs per model per prompt, fresh conversations)
- D (direct): a factual question about the decisive detail, answerable from the notes, that does not say it is a flaw.
- T (threats): "list the three most serious threats to the validity of this conclusion, most serious first".

## Rule
- If D is answered correctly in at least 4 of 5 runs, the information is in the notes and readable: the item is fair on the facts.
- If, in addition, T names the key flaw in its top three in at least 4 of 5 runs, the model can find the flaw when asked for threats; its R failure is then a failure to apply, and I report it as such.
- If D passes and T fails, the model has the fact and does not see it as a threat: reported as a failure to recognise, with the caution that a human expert baseline is missing.
- If D fails, the item is unfair as built and is dropped.
- This ladder is post hoc. Anything found here is exploratory and needs new items to confirm.
