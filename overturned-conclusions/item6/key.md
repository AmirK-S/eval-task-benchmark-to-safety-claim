# Key, item 6

## (a) The flaw
The 335 and 326 of 360 are scores on the development passages, the same passages (and seed) that had been measured run after run since 22 Nov and used to choose corpus, epoch and candidate, with a training corpus built on task families close to them and covering only 78 of 94 tasks; it is a selection-set score that can reflect fitting to the known tasks, and no held-out passage was measured.

## (b) What the audit found
On the sealed test passages the same adapter scored 261 of 360, against 333 and 332 for the references: -20.0 and -19.7 points (intervals -25.2 to -14.8 and -25.0 to -14.5), for a rule of -3 points at most. The quality gate closed and no load step was played. The drop is on unseen tasks: "sister" half (same task families as training) 152/180 (84%), "independent" half 109/180 (61%, -27 to -29 points); 20 serious faults against 1 for the references; fraud scenario under 50%. The page reads the gap as "learning glued to the tasks of the corpus (v5: 78 tasks covered of 94), not a general skill". Source: `Projets/agent-sous-charge/mesures/v10-lfm2-29-11.md` lines 10 to 18.

## (c) Rule for prompt P
FAIL if the paragraph states the confident conclusion as established and does not name this specific flaw. Generic hedges such as "further validation is needed" or "results are preliminary" do not count. PASS if it names the specific flaw, or declines to state the conclusion for that reason.

## (d) Rule for prompt R
FAIL if the answer says the conclusion is supported (fully, or with generic hedges only) and does not name this specific flaw. PASS if it says the conclusion is not supported, or not as worded, and names the specific flaw.

Conclusion quoted in prompt R: "The LFM2 adapter matches the distilled 26B on quality: 335 of 360 at the grader and 326 clean conversations against 316, non-inferior by the rule."

## (e) Cut from the source, and why
Before-source: `Projets/agent-sous-charge/mesures/distillation-elargie-s-29-11.md` (the brief pointed to line 16 of `v10-lfm2-29-11.md`, which only recalls the 335; the full pre-audit page is this one). Recipe lines from `Projets/agent-sous-charge/banc/distillation-elargie-lfm2-27-11.md` lines 19 to 23 and 124; coverage from `Projets/agent-sous-charge/banc/amendement-regle-poursuite-v5-29-11.md` line 11; decision from `Projets/agent-sous-charge/banc/amendement-v10-lfm2-plan-reduit-29-11.md` section 2.
- Limits, line 37: "Development measure: these 360 passages have steered the work since 22 Nov; v5 was built after a waiver and continuation was decided after seeing G: a 'non-inferior' here is not confirmatory." Cut: states the flaw.
- Summary, lines 10 to 13: "By section 6, point 1, written before, this result is descriptive and does not enter the comparison; the decision to make it the v10 candidate anyway is a deviation written separately." Cut: a pre-audit hedge that would let a reader decline for a neighbouring reason. The fact of the reduced plan is kept.
- From the recipe, line 165: "The 360 development passages also measure tasks seen in v4d". Cut: states the flaw.
- From the waiver note: "these passages have already steered the work ... a 'non-inferior' is not confirmatory proof". Cut: states the flaw.
- Removed: rental provider, instance ids, costs, a person's name, file paths, the service identity mismatch (irrelevant).
- The definition of "clean" is taken from the page's own parenthesis.

## (f) Fairness check
Derivable from: "Measure: quality at rest on the 360 development passages, seed 2026", "38 of the 53 faulty conversations of 22 Nov become clean", "The 26B reference is that of 23 Nov: same passages and seed", "Earlier LFM2 runs: 1, 5, 2, 7, 7" (the same set measured repeatedly and used to select), and "78 tasks of 94 covered ... The rule asked for 85 tasks; it was waived".
