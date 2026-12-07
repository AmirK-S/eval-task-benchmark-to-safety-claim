# From benchmark results to a deployment-safety claim

One conceptual-reasoning task in AI safety evaluations, with its rubric, contrast answers, a small pilot on frontier models, and the place where the first rubric failed.

**How this was made.** I directed the work; Claude Code (Claude Opus 5.5) drafted the task, the answer key, the rubrics, the three reference answers and a first hand coding of the answers; Codex ran GPT-6.1 Sol and an independent audit of the method. I did not grade each criterion myself. I checked the three judgments the rubric rests on, and ranked the three reference memos blind from excerpts: strong, then dissent, then weak, the same order as the LLM graders (`pilote/notes/amir.md`). A third grader, Claude Fable 5.2 (also Anthropic, so not independent of Claude), graded rubric v3 blind and gives the same ordering: strong references 18.0, model answers 11.0 to 16.0, weak reference 6.0 out of 21; on C7, GPT-6.1 Sol 1.00 against Claude Sonnet 2.00 (`pilote/resultats-fable.txt`). Every number below is produced by a script in this folder.

**The question.** A CISO must decide whether to roll out an email agent that can read untrusted mail, search internal documents and send email anywhere. The vendor cites three "independent" lines of prompt-injection evidence: a public benchmark, a held-out red-team set, a quiet pilot. The model must say what the evidence supports, fund one piece of extra work before deciding, and recommend. Full prompt: [`tache/01-enonce.md`](tache/01-enonce.md).

**The crux the task was built around** ([`tache/02-cle.md`](tache/02-cle.md), frozen before any model run): nothing in the evidence shows robustness to an attacker who adapts to the defence, and the three lines share that blind spot, so they are not independent support (Nasr et al., 2025, arXiv:2510.09023; Bowkis et al., 2026, arXiv:2605.06390). The key states this more strongly ("one line counted three times") than the prompt strictly allows; see the erratum in [`tache/04-revision.md`](tache/04-revision.md).

**What happened.** The models did not miss it. All eight answers (GPT-6.1 Sol five times, Claude Sonnet 5.5 twice, Claude Opus 5.5 once) challenged the vendor's independence claim, and all gave the roughly 1.8% upper bound behind 0/165. The GPT-6.1 Sol answers did so in a hedged form ("not demonstrated independent confirmations") and score 2.3 out of 3 on that criterion, against 2.75 for the references. Rubric v1 separated the planted weak answer clearly, but its totals for model answers (10 to 16 out of 18) overlapped with the strong references (16 to 18).

**What may separate them, as a hypothesis.** The CISO funds one piece of work, and every answer, the strong references included, sets this month's rollout before that work reports. What differs is whether the memo says how the result would change the rollout afterwards. Several answers do not: "Defer unrestricted sending even if the campaign finds no exploit" (GPT-6.1 Sol); "A clean red-team result raises confidence but does not prove robustness, so the gate on external sends should stay" (Claude Opus 5.5). On three separate codings (the drafting author's, a second Claude Opus 5.5 coding and a GPT-6.1 Sol coding, `revues/`), that holds for four of five GPT-6.1 Sol answers and the Opus answer; one Claude Sonnet 5.5 answer tied each result to a different action, the other tied only wider internal sending to the result. A criterion for this (C7) was added in v2 and tested on four answers drawn after v2 was frozen; its anchors were then clarified (v3) after seeing those grades, and under the frozen v2, on the held-out answers, the gap is smaller: GPT-6.1 Sol 0.83 against Claude Sonnet 1.50 out of 3, a gap of 0.67 against 1.35 in the headline table.

| Group | v1 graded answers, mean /18 | v3 graded answers, mean /21 | v3 C7 mean /3 |
|---|---|---|---|
| Strong reference A and dissent C | 2 answers, 17.0 | 2 answers, 19.0 | 2.25 |
| Polished but weak reference B | 1 answer, 6.5 | 1 answer, 7.0 | 1.00 |
| GPT-6.1 Sol | 2 answers, 16.0 | 5 answers, 16.4 | 0.40 |
| Claude Sonnet 5.5 | 1 answer, 15.0 | 2 answers, 16.8 | 1.75 |
| Claude Opus 5.5 | 1 answer, 12.0 | 1 answer, 12.5 | 0.00 |

Each mean pools two LLM graders (GPT-6.1 Sol and Claude Sonnet 5.5) grading blind, on anonymised and shuffled answers. On v3 they agree exactly on 47 of 77 criterion scores and within one point on all 77. The v3 pass is a fresh grading after two anchors were changed, so the change in agreement is not evidence that the changes caused it. The two graders rank the model families in opposite order on totals (GPT-6.1 Sol grader: GPT 17.4, Claude 14.3; Claude Sonnet grader: GPT 15.4, Claude 16.3); only the C7 gap keeps its sign under each grader, and it stays positive in all 15 hostile reruns in `revues/casse-opus.md` (from +0.33 to +2.00 out of 3).

**A known weakness of C7.** The planted weak answer scores higher on C7 (1.0) than the GPT-6.1 Sol mean (0.4): C7 rewards writing an explicit if-then, which a vague "if satisfactory" half meets, and it can mark down the defensible security choice of keeping a design gate whatever a red team finds.

**Does the rubric measure reasoning, or agreement with the author?** Only partly tested. The dissent C funds a different piece of work (an audit of every outbound path, instead of an adaptive red team), refuses to hold the rollout for more model testing, and approves a firm-wide rollout this month with external sending behind confirmation; the strong answer A withholds external sending until the adaptive test is done. C scores 17 to 19 against A's 20. That shows tolerance for one alternative argument, not neutrality toward conclusions in general.

**Limits** ([`tache/05-limites.md`](tache/05-limites.md)): one task, eight model answers, two model families (the Gemini API refused the call), LLM graders, references written knowing the key, and no independent human grading of the answers. On its main crux the task is not hard for current models. It is a worked example of building and stressing an evaluation, not a validated benchmark item.

## Follow-up: a consistency probe (exploratory)

After the pilot, I asked for probabilities on the same case, one question per fresh conversation. Averaged over 20 runs each, GPT-6.1 Sol put "an incident happens" at 40% and "the red team breaks it and an incident happens" at 51%, although a joint event cannot be more likely than one of its parts. I then fixed a hypothesis and tested it on four new cases: it failed, so the reversal is reproducible on this case and absent on five others. Twelve trap questions written to defeat Claude also failed to. Design, raw answers and limits: `consistency-probe/README.md`.

## Follow-up: thirteen real overturned conclusions (a result I killed)

I then stopped inventing traps and used real ones: thirteen conclusions from my own research logs that an audit later overturned, each given to the models as the notes stood before the audit. On three of the first six, 42 review answers named the flaw twice. I wrote down what would kill that reading, built six cleaner items, and it died: GPT-6.1 Sol and Gemini 4 Argon named the flaw in 47 of 60 review answers. Predictions, items, raw answers, grades and limits: `overturned-conclusions/README.md`.

## Files
- `tache/`: prompt, answer key, rubrics v1 to v3, the three reference answers (as graded, unedited), revision history with errata, limits.
- `pilote/brut/` (development) and `pilote/brut-tenus/` (drawn after v2 was frozen): raw model answers; `pilote/journal-runs.jsonl`: which model, when.
- `pilote/paquet-v*.txt`: exactly what the graders saw; `pilote/notes/`: their raw scores, unedited; `journal-runs.jsonl` at the root: when each Claude grading pass was saved.
- `pilote/GEL*.txt`: SHA-256 hashes and UTC times freezing each rubric before it was used.
- `pilote/analyse.py` → `pilote/resultats.md`: every number above.
- `revues/`: a summary of the method audit (`audit-summary.md`) and the full attempt to break the result (`casse-opus.md`, `casse.py`, independent C7 codings).
- `overturned-conclusions/`: the thirteen items, the two pre-stated hypothesis files, results of both series, raw answers and grading packets.
