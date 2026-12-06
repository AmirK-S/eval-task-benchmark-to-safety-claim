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

- One scenario shows the effect. On a second scenario (a dangerous-capability evaluation, `coh/q2-*.txt`, 8 draws each), GPT-6.1 Sol was coherent: 60% for the single event, 49% for the joint.
- The Claude samples are small (4 draws each) and ran as subagents inside Claude Code, which adds its own system prompt.
- The case and the questions were written with Claude Code. A result that looks better for Claude than for GPT, on a task Claude wrote, deserves that caveat.
- Other attempts failed and are not hidden: twelve trap questions with checkable answers, written by GPT-6.1 Sol to defeat Claude (`candidats-sol.md`), were all answered correctly by Claude Opus 5.5 and Sonnet 5.5.
