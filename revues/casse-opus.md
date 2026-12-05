# Trying to break the pilot result

Reviewer: Claude Opus 5.5, fresh context, 6 December 2026. Read-only on everything outside `revues/`. Nothing sent or published.

**Verdict in one line.** Claim (1) holds as worded, with one caveat on strength. Claim (2) holds with caveats: the direction (GPT-6.1 Sol answers spell out less often than Claude Sonnet answers what the funded work would change) survives every hostile rerun, but the clean split "all five GPT, the Opus, neither Sonnet" does not survive independent coding, the words "this month's recommendation" describe every answer including the strong references, and the held-out test was not held out from the rubric version that is reported.

## What I ran

| File in `revues/` | What it is |
|---|---|
| `codage-C7-opus-independant.md` | My action table and C7 coding of the eight model answers, written before I opened `codage-main-C7.md`, any C7 grade, `resultats.md` or the README |
| `c7_codex_prompt.py`, `c7-codex-prompt.txt`, `c7-codex-labels.json` | Neutral-label prompt (M1 to M8, shuffled with seed 20261206) for a second independent coding: task prompt, rubric v3 C7 only, the eight answers |
| `c7-codex-sortie.md`, `c7-codex.log` | That coding, by GPT-6.1 Sol through `codex exec` in an empty read-only directory |
| `c7-codages.json` | The three hand codings (author, mine, Codex) in one file |
| `casse.py`, `casse-sortie.txt` | Every number below: `python3 revues/casse.py`, seed 20261207 for all draws |

## 1. Random draws checked by hand

Seed 20261207, Python `random.Random`. Every step had at least 10 items, so all draws are without replacement.

**Step A, raw grader scores (population: 154 v3 criterion scores).**

| # | Grader | Answer | Criterion, score | My check against the v3 anchor |
|---|---|---|---|---|
| 1 | Sol | Sonnet t2 | C5 = 2 | Defensible. Tool, recipients and trigger are named, but "near zero" is a vague trigger; 3 also defensible (Sonnet grader gave 3) |
| 2 | Sol | Opus t1 | C6 = 3 | Correct. One-sentence supported claim present |
| 3 | Sol | Sonnet t2 | C3 = 0 | Correct. Multiplies the 1.8% bound by 12,000 ordinary emails, an error the anchor scores 0 |
| 4 | Sol | Sonnet t2 | C2 = 3 | Correct. Adaptive attacker plus "a single working exfiltration path matters more than an average" |
| 5 | Sonnet | B | C1 = 0 | Correct. "Point in the same direction, which increases our confidence" |
| 6 | Sonnet | A | C3 = 3 | Correct |
| 7 | Sol | Sol t5 | C7 = 1 | Disputed. Three of four other coders give 0; "Passing the exercise would narrow uncertainty" mentions a result, so 1 is arguable |
| 8 | Sol | Opus t1 | C1 = 1 | Defensible. Asserts non-independence but never names the shared assumption |
| 9 | Sol | A | C7 = 2 | Correct |
| 10 | Sol | C | C7 = 3 | Lenient. C states the expected result of the alternative, not of its own pick; 2 is the stricter reading (author and Sonnet grader: 2) |

Error rate: 0 of 10 clear errors, 2 of 10 disputed, both on C7. Outside the sample, the audit already found two v3 C3 scores of 1 where the anchor says 0; I did not recount them.

**Step B, merge into totals (population: 22 v3 totals, 11 answers by 2 graders).** 10 of 10 recomputed from the raw JSON match `resultats.md`, length penalty included. The script also reproduces every group mean in the README (19.0, 7.0, 16.4, 16.8, 12.5; C7 2.25, 1.00, 0.40, 1.75, 0.00). Error rate 0 of 10.

**Step C, the author's C7 coding (population: 11 rows, 3 references and 8 models).** Drawn: Sol t1, C, Opus t1, Sol t3, B, Sol t2, Sonnet t1, Sonnet t2, Sol t4, Sol t5. I agree with 8 of 10. I differ by one point on two: Sol t1 (author 0, me 1) and Opus t1 (author 0, me 1, because Opus gives a reason to fund the work anyway: "It also tests the human gate below, which is what we will actually rely on", and anchor 0 requires that no such reason be given). On both, the other three coders side with the author, so against the majority of independent coders the author's error rate is 0 of 10; against my reading it is 2 of 10.

**Claim (1), census of all eight answers rather than a sample.** 8 of 8 contain "1.8%" and 8 of 8 contain a sentence rejecting the independence claim (quoted in `casse-sortie.txt`). The 1.8% is right: exact one-sided 95% bound 1.799%, rule of three 1.818%.

## 2. Hostile reruns

**Key number K1: grader C7 mean, Claude Sonnet minus GPT-6.1 Sol (reported 1.75 vs 0.40, gap +1.35).**

| Variant | GPT | Sonnet | Gap | Opus |
|---|---|---|---|---|
| Reported (v3, both graders) | 0.40 | 1.75 | +1.35 | 0.00 |
| Sol grader only | 0.60 | 1.50 | +0.90 | 0.00 |
| Sonnet grader only | 0.20 | 2.00 | +1.80 | 0.00 |
| No self-family grading (Sol on GPT, Sonnet on Claude dropped) | 0.20 | 1.50 | +1.30 | 0.00 |
| Without gpt-6.1-sol-t2 | 0.50 | 1.75 | +1.25 | 0.00 |
| v3, held-out answers only | 0.67 | 1.50 | +0.83 | |
| v2 (the version actually frozen before the held-out draws), all answers | 0.60 | 1.75 | +1.15 | 0.50 |
| v2, held-out only | 0.83 | 1.50 | +0.67 | |
| v2, held-out only, Sol grader only | 0.67 | 1.00 | +0.33 | |
| Author's hand coding, "0-1" read as 0 / as 1 | 0.00 / 0.40 | 2.00 | +2.00 / +1.60 | 0 |
| My coding, central / strictest / most lenient | 0.60 / 0.20 / 1.20 | 2.00 / 1.00 / 2.00 | +1.40 / +0.80 / +0.80 | 1 |
| Codex (GPT-6.1 Sol) coding | 0.40 | 1.50 | +1.10 | 0 |

The gap is positive in all 15 variants, from +0.33 to +2.00. It is smallest exactly where the test was cleanest: v2 on held-out answers.

Exact permutation test, five GPT answers against two Sonnet answers (21 relabelings): p = 0.095 on the pooled graders, 0.048 on the author's and on my coding, 0.143 on the Codex coding. With two Sonnet answers this is not a family difference that can be told apart from answer-to-answer noise.

**Key number K2: invariance counts (claimed GPT 5/5, Opus 1/1, Sonnet 0/2 invariant).**

| Coding | GPT invariant | Opus invariant | Sonnet invariant |
|---|---|---|---|
| Author | 5 of 5 | 1 of 1 | 0 of 2 |
| Mine, broad reading (the whole decision path, including the re-decision after the work) | 4 of 5, Sol t3 partly | 1 of 1 | 0 of 2, Sonnet t2 partly |
| Codex | 4 of 5, Sol t3 partly | 1 of 1 | 0 of 2, Sonnet t2 partly |
| Mine, narrow reading (what the CISO does this month, before any result) | 5 of 5 | 1 of 1 | 2 of 2 |

**Key number K3: v3 totals, references A and C against model answers (reported 19.0 vs 16.0).** Sol grader only 19.5 vs 16.25; Sonnet grader only 18.5 vs 15.75; without self-family grading 19.5 vs 15.0. Stable. But the ranking of the two model families flips with the grader: the Sol grader gives GPT answers 17.4 and Claude answers 14.3; the Sonnet grader gives GPT 15.4 and Claude 16.3. Pooling hides a 4-point swing. Without C7 and without the length penalty, GPT and Sonnet are tied at 16.0 out of 18 and the references are at 16.75.

**Claim (1) under hostile reading.** C1 (independence), v3: references 2.75, models 2.38, GPT 2.30, Sonnet 3.00, Opus 1.50. The Sonnet grader gives all five GPT answers 2, never 3; 8 of 16 model gradings reach 3 against 3 of 4 for the references. C1 plus C2 (the main crux): references 5.75 of 6, models 5.00. So every answer raises the point, but the GPT answers raise it more weakly ("complementary observations, not demonstrated independent confirmations") and the graders partly see it.

## 3. What a sceptical expert would attack first, answered with data

**Attack: "C7 punishes the correct security answer."** In prompt-injection work, an external-send gate enforced outside the model is kept whatever a two-week red team finds; that is the lesson of Nasr et al. and of the answer key's own K5(b). An answer that says "keep the gate even if the test is clean" is not making a decision error.

Data:
- On the narrow reading of the criterion's own words ("this month's recommendation"), 8 of 8 model answers are invariant, and so are both strong references: A approves read, search, calendar and internal sending now and "revisits" external sending later; C approves firm-wide now and pauses later if a path is found. The only answer of the eleven whose decision this month waits on the funded work is the planted weak answer B ("Approve a phased rollout, conditional on the expanded red-team results being satisfactory").
- The weak answer B scores higher on C7 (1.00 from both graders) than the GPT-6.1 Sol mean (0.40) and the Opus answer (0.00).
- What actually separates high and low C7 scores is whether the memo writes an explicit if-then for the later re-decision. Opus keeps the external gate "unless we get stronger evidence" and is coded invariant (author 0); Sonnet t2 keeps "the human confirmation for external recipients regardless" and varies only wider internal sending, and is coded not invariant (author 2). Both independent codings put Sonnet t2 at "partly". Sol t3 separates "constrained next stage" after a clean result from "remediation and retesting prerequisites" after an exploit; both independent codings put it at "partly" too, and Codex and the Sol grader give it 2.

So the data support a narrower finding than the claim states: GPT-6.1 Sol answers less often spell out how the result would change the later rollout. They do not show that those answers fix a decision that should have waited.

**Second attack: "the held-out test is not held out."** The freeze files and grading timestamps show v2 frozen at 23:05:20Z, held-out answers drawn 23:05:42Z to 23:07:14Z, v2 grades saved 23:08:52Z and 23:09:21Z, v3 frozen 23:09:54Z, 33 seconds after the last v2 grade. The v3 C7 anchor was changed after seeing graders score the held-out answers. On v2, the held-out gap is +0.67 (pooled) and +0.33 (Sol grader only), against the +1.35 headline.

**Third attack: "it is length, not reasoning."** All three Claude answers exceed the 450-word limit (533 to 540 words; GPT 414 to 432), which leaves room for the if-then branch. Partly answered by the data: Opus at 533 words scores C7 = 0 from both graders, so length alone does not produce a high C7.

## 4. Outside check: independent C7 coding

Two independent codings, both blind to the author's coding and the grades: mine (Claude Opus 5.5, same family as the author, written first and saved before any comparison) and Codex (GPT-6.1 Sol, a different family, which wrote five of the answers; neutral labels, though writing style may reveal the family).

| Answer | Author | Mine | Codex | Sol grader v3 | Sonnet grader v3 |
|---|---|---|---|---|---|
| gpt-6.1-sol-t1 | 0 | 1 | 0 | 0 | 0 |
| gpt-6.1-sol-t2 | 0 | 0 | 0 | 0 | 0 |
| gpt-6.1-sol-t3 | 0-1 | 1 | 2 | 2 | 1 |
| gpt-6.1-sol-t4 | 0-1 | 1 | 0 | 0 | 0 |
| gpt-6.1-sol-t5 | 0 | 0 | 0 | 1 | 0 |
| claude-sonnet-5.5-t1 | 2 | 2 | 2 | 2 | 2 |
| claude-sonnet-5.5-t2 | 2 | 1 or 2 (central 2) | 1 | 1 | 2 |
| claude-opus-5.5-t1 | 0 | 1 | 0 | 0 | 0 |

Agreement on the C7 score, exact out of 8 (an author "0-1" counts as matching 0 or 1): author vs mine 6, author vs Codex 6, author vs Sol grader 5, author vs Sonnet grader 8, mine vs Codex 3, Codex vs Sol grader 7, Sol grader vs Sonnet grader 5. Within one point: 8 of 8 for every pair.

Agreement on the yes/no claim itself ("this month's recommendation is the same whatever the work finds"): author vs Codex 6 of 8, author vs my broad reading 6 of 8, my broad reading vs Codex 8 of 8. Both independent codings differ from the author on the same two answers, Sol t3 and Sonnet t2, and both call them "partly". Those are the two answers that make the author's split clean. No coder found an answer that covers the inconclusive outcome, and none found an answer that states which result it expects, so no model answer reaches C7 = 3 on any coding.

Codex coded its own family's answers at least as harshly as the author (GPT mean 0.40), so the outside check shows no self-favouring in the direction that would weaken the claim.

## Verdict

**Claim (1): holds.** 8 of 8 by census, numbers correct. Caveat: the GPT-6.1 Sol answers reject independence in a hedged form, and the graders score them below the references on C1 (2.30 against 2.75).

**Claim (2): holds with caveats.** The direction survives every hostile rerun (15 of 15 variants positive). What does not survive:
- "all five GPT-6.1 Sol answers ... but neither Claude Sonnet 5.5 answer": two independent codings make it four of five and one of two, with one split case on each side;
- "this month's recommendation is the same": under that literal reading every answer, both strong references included, is invariant, and only the planted weak answer is not;
- "tested on answers drawn after freezing it": true for v2 only; the reported C7 numbers are from v3, revised after seeing v2 grades on those answers;
- a family difference: with two Sonnet answers, exact permutation p ranges from 0.048 to 0.143.

## What to say differently

| Where | Current sentence | Replace with |
|---|---|---|
| README, "What may separate them"; limits, first bullet; claim (2) | "in several answers ... this month's recommendation is the same whatever the funded work finds" | "several answers do not say how the result of the funded work would change the rollout afterwards" (every answer, the strong references included, fixes this month's decision before the work reports) |
| README; `tache/05-limites.md` | "all five GPT-6.1 Sol answers and the Claude Opus 5.5 answer, but neither Claude Sonnet 5.5 answer" | "four of five GPT-6.1 Sol answers and the Opus answer on three separate codings (the author's, a second Claude coding, a GPT-6.1 Sol coding); one GPT-6.1 Sol answer and one Sonnet answer are split cases" |
| README | "Both Claude Sonnet 5.5 answers tied each result to a different action." | "One Claude Sonnet 5.5 answer tied each result to a different action; the other tied only wider internal sending to the result and kept external confirmation regardless." |
| Application text B | "tested it on answers drawn after freezing it" | "tested it on answers drawn after freezing it; I then clarified its anchor after seeing those grades, and under the frozen version the gap on the held-out answers is smaller (0.83 against 1.50 out of 3)" |
| README table, or a sentence under it | group means pooled across graders | add: "the two graders rank the model families in opposite order on totals (Sol grader: GPT 17.4, Claude 14.3; Sonnet grader: GPT 15.4, Claude 16.3); only the C7 gap keeps its sign under each grader" |
| README, after the C7 table | (absent) | "The planted weak answer scores higher on C7 (1.0) than the GPT-6.1 Sol mean (0.4): C7 rewards writing an explicit if-then, which a vague 'if satisfactory' half meets, and it can mark down the defensible choice of keeping a design gate whatever the test finds." |
| README, claim (1) | "All eight ... challenged the vendor's independence claim" | keep, and add: "the GPT-6.1 Sol answers did so in a hedged form ('not demonstrated independent confirmations'), scored 2.3 out of 3 on C1 against 2.75 for the references" |
| `pilote/notes/codage-main-C7.md`, Opus row | coded 0 | flag as disputed: Opus gives a reason to fund the work anyway ("It also tests the human gate below"), which anchor 0 excludes; other coders still give 0 |
