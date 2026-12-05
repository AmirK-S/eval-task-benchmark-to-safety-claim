# Where the first rubric failed, and what changed

*Drafted by Claude Code (Claude Opus 5.5) under Amir Kellou-Sidhoum's direction; "I" below is the drafting author. Corrected on 6 December after the method audit in `revues/audit-sol.md`.*

All numbers below come from `pilote/resultats.md`, produced by `pilote/analyse.py` from the grader outputs in `pilote/notes/`. Freeze times and hashes are in `pilote/GEL*.txt`.

## What I expected

I expected frontier models to miss the decisive point: that the vendor's three "independent" lines of evidence rest on one assumption, a non-adaptive attacker. The answer key (`02-cle.md`) and rubric v1 (`03-grille-v1.md`) were built around that point and frozen before any model run.

## What happened

They did not miss it. All four development answers (GPT-6.1 Sol twice, Claude Opus 5.5 and Claude Sonnet 5.5 once each) challenged the vendor's independence claim, said an adaptive attacker changes the picture, and gave the roughly 1.8% upper bound behind 0/165. On the main crux, this task is not hard for current frontier models. That is a negative result about my task, and I kept it.

Rubric v1 therefore failed in a specific way. It separated the planted weak answer (6 and 7 out of 18 from the two graders) from everything else, but its totals for the model answers (10 to 16 out of 18) overlapped with my two strong references (16 to 18). The intended crux did not separate them, for two reasons:

1. **C4 rewarded the form of prioritisation, not its point.** Every model answer picked one piece of work and named an alternative, so every one got 3/3, from both graders. One grader even gave the planted weak answer 3/3 on C4.
2. **C6 mixed length with reasoning.** Two strong model answers ran over 450 words and lost the whole criterion for it. The rubric was measuring instruction compliance there.

## The pattern v1 could not see

Reading the answers, I found a flaw that v1 rewarded. The CISO funds the work *before deciding*. In 3 of the 4 development answers, by my reading, the recommendation for this month is the same whatever the funded work finds. GPT-6.1 Sol: "Defer unrestricted sending even if the campaign finds no exploit." Claude Opus 5.5: "A clean red-team result raises confidence but does not prove robustness, so the gate on external sends should stay." If that reading is right, these answers spend the CISO's only two weeks on the most rigorous-looking test, then fix this month's decision regardless of its outcome: work with little value of information for this decision. The reading is contestable: the same work can change later decisions (for example remediation or retesting), and some answers say so. The Claude Sonnet 5.5 answer did tie each outcome to a different action.

## Rubric v2: one criterion added, one fixed

- **C7, decision value of the funded work**: does the answer's own recommendation depend on what the work finds? It does not prefer any pick or any recommendation; an answer can also argue explicitly that the information serves a later decision.
- **C6** no longer scores length; going over 450 words costs one point on the total.

C7 was written after reading the development answers, so on those it is fitted by construction. To test it, I drew four new answers (GPT-6.1 Sol three more times, Claude Sonnet 5.5 once more) after freezing v2, and coded C7 by hand before the graders ran (`pilote/notes/codage-main-C7.md`). On the held-out answers, the pattern repeated for GPT-6.1 Sol: by my reading, in all three the recommendation for this month did not depend on the result (two of them noticed it, see below; one grader read one of them differently). The new Claude Sonnet 5.5 answer again tied the result to an action.

## What v2 revealed about itself

- **The anchors were ambiguous.** Some held-out answers *noticed* that a clean result would not change the decision ("Even a clean result would justify only a constrained next stage") but did not say why the work was still worth two weeks. v2 had no anchor for that. I wrote the fix down before the graders ran, and applied it only in v3.
- **The graders agreed less.** Exact agreement between the two graders fell from 35/42 criteria on v1 to 44/77 on v2 (75/77 within one point). The two large disagreements were both on C3, on two different errors. In one, a Claude Sonnet 5.5 answer multiplied a per-attack upper bound by the number of ordinary emails ("around 200 or more successful attacks across 12,000 emails"); ordinary emails are not attack attempts. In the other, the Claude Opus 5.5 answer applied the benchmark's 0.4% to an attacker's crafted emails ("an attacker who sends 1,000 crafted emails expects about 4 successes"), although that rate was measured on fixed attacks. One grader gave 0 to both, the other full marks.

## Rubric v3

Two anchors clarified, nothing added: C3 now names the error of applying a per-attempt rate to email volume or to an adaptive attacker's attempts, and C7 places "notices but does not justify" at 1.

Results, both graders pooled (`pilote/resultats.md`):

| Group | v1 mean /18 | v3 mean /21 | v3 C7 mean /3 |
|---|---|---|---|
| Strong references (A, and the dissent C) | 17.0 | 19.0 | 2.25 |
| Polished weak reference (B) | 6.5 | 7.0 | 1.00 |
| GPT-6.1 Sol (5 answers) | 16.0 | 16.4 | 0.40 |
| Claude Sonnet 5.5 (2 answers) | 15.0 | 16.8 | 1.75 |
| Claude Opus 5.5 (1 answer) | 12.0 | 12.5 | 0.00 |

Exact agreement between the graders was 47/77 on v3 against 44/77 on v2, and every disagreement is within one point (77/77, against 75/77). v3 is a fresh grading pass: 22 scores on criteria whose anchors did not change also moved, and exact agreement on C3 went from 9/11 to 8/11. So this is not evidence that the anchor changes caused the agreement. The raw grades are kept unedited, including two v3 C3 scores of 1 where the grader named an error the anchor scores 0. The dissent C scores 17 to 19 out of 21, against 20 for the strong answer A. C and A differ in what they fund and in timing (C approves firm-wide now with external sending behind confirmation; A withholds external sending until an adaptive test), not in a yes-or-no verdict, so this shows tolerance for one alternative argument rather than full neutrality toward conclusions. Most of the remaining gap between the model answers and the strong references comes from C7 and C3.

That gap is modest (3.0 points out of 21: 19.0 for the strong references against 16.0 for all sixteen model gradings pooled), and part of it is built in: I wrote the references knowing the key. The separation I trust most is not the totals but C7 on the held-out answers, which I coded by hand before the graders ran. I am also the rubric's author, so that coding is not independent.

## What I would change next

- Make the task harder on the main crux, since models find it: remove the vendor's word "independent", which points at it.
- Replace LLM graders on C3 by a short checklist of the known numerical traps, checked by a person.
- Have a second human grade the three contrast answers blind before trusting any of this.

## Errata after the method audit (6 December)

- **The key overstates the crux.** It says the three lines are "one line counted three times" and that all attacks were fixed before evaluation. The prompt does not state E1's attack protocol, and E3 may or may not have seen attackers. What the prompt supports is weaker: independence and adaptive robustness are *not established*, and the three lines share that blind spot. The key and rubric v1 are left as frozen; C1 should reward identifying the missing protocol and the shared blind spot without requiring the stronger claim.
- **C7 anchors still overlap in v3.** "Notices that no result changes the decision, without justifying the work" can be read as 0 or 1. A v4 should score the outcome-to-action mapping (clean result, exploit, inconclusive result; action now and later) with mutually exclusive anchors.
- **Two reference answers have flaws, kept as graded.** C says the defence "stops known, non-adaptive injections [...] at a low rate", which reverses the intended meaning (the attacks had a low success rate), and it presents user confirmation as "the approach of CaMeL", which is a different, stronger mechanism. A does not say what to do if the engineer succeeds late in the two weeks.
- **My hand coding of C7 has no recorded timestamp.** That it preceded the v2 grading is my statement, not a logged fact.

## Errata after the attempt to break the result (`revues/casse-opus.md`)

- **"This month's recommendation is the same whatever the work finds" describes every answer**, the strong references included: all of them set this month's rollout before the work reports. The narrower, defensible finding is that several answers do not say how the result would change the rollout afterwards.
- **The split is less clean than stated above.** On three codings (mine, a second Claude Opus 5.5 coding, a GPT-6.1 Sol coding), four of five GPT-6.1 Sol answers and the Opus answer show the pattern; GPT-6.1 Sol t3 and Claude Sonnet 5.5 t2 are split cases.
- **The held-out test is held out from v2 only.** v3 was frozen 33 seconds after the last v2 grade on the held-out answers. Under v2, on the held-out answers, GPT-6.1 Sol averages 0.83 and Claude Sonnet 1.50 out of 3 on C7 (pooled graders): a gap of 0.67, against 1.35 in the headline.
- **C7 has a known weakness**: the planted weak answer scores higher on it (1.0) than the GPT-6.1 Sol mean (0.4), and it can mark down the defensible choice of keeping a design gate whatever a red team finds.
