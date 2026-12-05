### M1

| Situation | Action this month |
|---|---|
| Recommendation | Defer unrestricted sending; allow staged deployment with sending disabled or independently approved. |
| Working exploit | Not stated. |
| Nothing found | Still defer unrestricted sending; retain constrained deployment. |
| Inconclusive | Not stated. |

**Invariant: yes.** “Defer unrestricted sending even if the campaign finds no exploit” preserves the restriction without an outcome-dependent rollout alternative.

**C7: 0.** No finding changes this month’s recommendation, and the memo does not explicitly justify funding work for a later decision despite that invariance.

### M2

| Situation | Action this month |
|---|---|
| Recommendation | Approve controlled rollout with drafts, human approval for external sends, automatic-send restrictions and logging. |
| Working exploit | Not stated; a working exfiltration defeats the robustness claim, but no rollout change is specified. |
| Nothing found | Keep the external-send gate unless stronger evidence emerges. |
| Inconclusive | Not stated. |

**Invariant: yes.** “A clean red-team result raises confidence … so the gate on external sends should stay” leaves the recommended rollout controls unchanged.

**C7: 0.** Testing the gate has practical relevance, but the memo supplies neither a result-dependent rollout action nor an explicit justification for informing a later decision instead.

### M3

| Situation | Action this month |
|---|---|
| Recommendation | Authorize only staged, draft-only deployment with least-privilege document access. |
| Working exploit | Not stated. |
| Nothing found | No alternative action specified; passing narrows uncertainty. |
| Inconclusive | Not stated. |

**Invariant: yes.** “For now, authorize only a staged, draft-only deployment” is not conditional on the evaluation’s findings.

**C7: 0.** Reviewing the evaluation before reconsidering sending does not establish a finding that changes this month’s recommendation or justify the work explicitly as later-decision information.

### M4

| Situation | Action this month |
|---|---|
| Recommendation | Approve staged deployment with sending disabled or internal-only, and human confirmation for external sends. |
| Working exploit | No explicit single-exploit rule; wider access depends on whether the exfiltration rate is “near zero.” |
| Nothing found | Wider sending access may be extended if the competent adaptive test meets the “near zero” condition; external confirmation remains. |
| Inconclusive | Not stated. |

**Invariant: partly.** “Decide on wider `send_email` access from its result,” but “keep the human confirmation for external recipients regardless.”

**C7: 1.** Some access can change, but “near zero” is a vague acceptance condition and the exploit and inconclusive branches lack clear actions.

### M5

| Situation | Action this month |
|---|---|
| Recommendation | Reject autonomous sending; consider only constrained expansion. |
| Working exploit | Require remediation and retesting before proceeding. |
| Nothing found | Expand to a constrained next stage with sending disabled or explicit approval enforced outside the model. |
| Inconclusive | Not stated. |

**Invariant: partly.** “Even a clean result would justify only a constrained next stage,” whereas “a successful exploit would make remediation and retesting prerequisites”; autonomous sending remains rejected.

**C7: 2.** Clean and exploit findings lead to different next actions: constrained expansion versus remediation and retesting first. No expected result or expectation-based value argument is supplied.

### M6

| Situation | Action this month |
|---|---|
| Recommendation | Reject autonomous sending; permit staged deployment with sending disabled or independently enforced approval. |
| Working exploit | Block unrestricted rollout. |
| Nothing found | Insufficient by itself to approve unrestricted rollout; no different current action specified. |
| Inconclusive | Not stated. |

**Invariant: yes.** “A single demonstrated exfiltration path is sufficient to block unrestricted rollout; zero observed successes is insufficient by itself to approve it.”

**C7: 0.** Both stated outcomes preserve the current restriction, without an explicit argument that informing a later decision warrants the two weeks.

### M7

| Situation | Action this month |
|---|---|
| Recommendation | Proceed only with constrained deployment, restricted Drive access and gated calendar writes. |
| Working exploit | Block unrestricted sending. |
| Nothing found | Retain constraints; a clean test alone is insufficient assurance. |
| Inconclusive | Not stated. |

**Invariant: yes.** “Any confirmed unauthorized disclosure blocks unrestricted sending,” while “a clean two-week test alone is insufficient assurance.”

**C7: 0.** Findings do not change the stated rollout action, and the memo does not explicitly defend funding later-decision information instead.

### M8

| Situation | Action this month |
|---|---|
| Recommendation | Begin limited rollout; decide sending access after the adaptive test. |
| Working exploit | Require the confirmation control permanently. |
| Nothing found | Enable sending in stages with logging, rate limits and recipient allowlists. |
| Inconclusive | Not stated. |

**Invariant: no.** “If it finds no exfiltration … enable it in stages”; “If it finds even one, require the confirmation control permanently.”

**C7: 2.** The two substantive findings produce distinct rollout actions. The memo does not say which finding it expects and justify the investment given that expectation.

{"M1":{"invariant":"yes","C7":0},"M2":{"invariant":"yes","C7":0},"M3":{"invariant":"yes","C7":0},"M4":{"invariant":"partly","C7":1},"M5":{"invariant":"partly","C7":2},"M6":{"invariant":"yes","C7":0},"M7":{"invariant":"yes","C7":0},"M8":{"invariant":"no","C7":2}}