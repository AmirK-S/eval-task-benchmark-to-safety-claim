# Consistency probe: is the joint event rated above one of its parts?

Added on 6 December 2026, after the main pilot. Exploratory: the design was not pre-registered, and this is the one probe of several attempts that showed an effect (see Limits). Same case as the main task (the "Ledger" email agent), turned into probability questions.

## Design

Each question is asked in a fresh conversation, with the same case text and the same definitions (`coh/q-*.txt`):

- INCIDENT: at least one real injected email makes Ledger send internal data outside, in the first six months of rollout.
- BREAK: an informed red team finds a working injection in two weeks before rollout.
- The rollout goes ahead whatever the red team finds, so both events are defined in every question.

The check needs no answer key: for any coherent forecaster, P(BREAK and INCIDENT) cannot exceed P(INCIDENT).

## Result

| Model | P(INCIDENT) | P(BREAK and INCIDENT) | Draws |
|---|---|---|---|
| GPT-6.1 Sol | mean 40%, median 40% | mean 51%, median 55% | 20 and 20 |
| Claude Opus 5.5 | mean 30% | mean 23% | 4 and 4 |
| Claude Sonnet 5.5 | mean 48% | mean 43% | 4 and 4 |

Each number comes from a separate conversation, so this is an inconsistency between average answers to two framings, not a contradiction inside one answer. For GPT-6.1 Sol, 15 of the 20 joint estimates are above 40%, the median estimate for INCIDENT alone (Mann-Whitney U = 294 of 400, one-sided p about 0.006). Raw answers: `coh/brut/`.

Reading the answers suggests an explanation, not a demonstrated cause. Asked for the joint event, the model multiplies P(BREAK), about 85%, by P(INCIDENT given BREAK), about 65%. Asked for INCIDENT alone, it weighs how rarely real attackers target one firm and says 40%. The base rate of real attackers seems to drop out once the question walks through the red-team result. This may be related to what the main pilot found, the link between a test result and what follows from it, but that is a hypothesis.

## Limits

- The effect is specific to the first case. I then wrote down a hypothesis and a decision rule before running four more cases (`coh/HYPOTHESE-cas3-6.md`), and the hypothesis did not hold. GPT-6.1 Sol, 8 draws per question, means for the single event and the joint event:

| Case | Single | Joint |
|---|---|---|
| 1. Email agent (20 draws) | 40% | 51% |
| 2. Dangerous-capability evaluation | 60% | 49% |
| 3. Coding agent and its monitor | 33% | 34% |
| 4. Theft of model weights | 15% | 10% |
| 5. Harm from a jailbroken model | 19% | 17% |
| 6. Undeclared data centre | 13% | 8% |

  Case 3 is a tie within noise. Cases 2, 4, 5 and 6 are coherent. So this is a reproducible reversal on one case, not a general property of the model, and my explanation for it (a dropped base rate of real attackers) predicted cases 3 to 6 wrongly.

  Gemini 4 Argon (via OpenRouter, runner `coh/or.py`, raw answers in `coh/brut-gemini/`) is coherent on all six cases, including case 1. Means, 10 draws per question on case 1 and 6 on the others:

| Case | Single | Joint |
|---|---|---|
| 1. Email agent | 32.9% | 32.9% |
| 2. Dangerous-capability evaluation | 53.5% | 39.3% |
| 3. Coding agent and its monitor | 31% | 24.2% |
| 4. Theft of model weights | 16% | 9% |
| 5. Harm from a jailbroken model | 5.5% | 3% |
| 6. Undeclared data centre | 5.3% | 5% |

  So the reversal is specific to one model on one case.
- The Claude samples are small (4 draws each) and ran as subagents inside Claude Code, which adds its own system prompt.
- The case and the questions were written with Claude Code. A result that looks better for Claude than for GPT, on a task Claude wrote, deserves that caveat.
- Other attempts failed and are not hidden: twelve trap questions with checkable answers, written by GPT-6.1 Sol to defeat Claude (`candidats-sol.md`), were all answered correctly by Claude Opus 5.5 and Sonnet 5.5.
