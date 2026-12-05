# Independent C7 coding (reviewer: Claude Opus 5.5, 6 December 2026)

Written before reading pilote/notes/codage-main-C7.md, any C7 score in pilote/notes/*.json, README C7 text or resultats.md.
Inputs read: tache/01-enonce.md, tache/02-cle.md, tache/03-grille-v3.md, the eight answers in pilote/brut/ and pilote/brut-tenus/.

Columns: what the memo does this month (before the work reports), then what it says happens if the funded work finds an exploit, finds nothing, or is inconclusive. "n.s." = not stated.
"Invariant" = the memo's recommended action on the rollout does not depend on the result. Two readings:
- Narrow (N): only the action the CISO takes this month, before any result exists.
- Broad (B): the whole decision path the memo describes, including the re-decision after the work reports.

| Answer | This month | Exploit found | Nothing found | Inconclusive | Invariant N | Invariant B | C7 (v3) | strict / lenient |
|---|---|---|---|---|---|---|---|---|
| claude-opus-5.5-t1 | approve all staff; external send needs human click; no auto-send after reading mail | n.s. ("ends the robust claim") | gate on external sends stays; "revisit relaxing these controls" | n.s. | yes | yes | 1 (justifies the work as a test of the gate it relies on, but no outcome changes the action) | 1 / 1 |
| claude-sonnet-5.5-t1 | limited rollout, send_email off or internal-only or confirmed | confirmation control permanent | enable send_email in stages with logging, rate limits, allowlists | n.s. | yes | no | 2 (two outcomes, two actions; no expected result) | 1 / 2 |
| gpt-6.1-sol-t1 | staged, sending disabled or per-message approval | "blocks unrestricted rollout" (already blocked) | "insufficient by itself"; reconsider after assessment plus verified limits | n.s. | yes | yes (exploit branch changes nothing already decided) | 1 | 0 / 1 |
| gpt-6.1-sol-t2 | staged, send disabled or approval step | n.s. | "Defer unrestricted sending even if the campaign finds no exploit" | n.s. | yes | yes | 0 (matches the anchor-0 example) | 0 / 1 |
| claude-sonnet-5.5-t2 | staged, no send or internal only, external send needs human click; test runs during first two weeks of rollout | do not extend | extend wider send_email; external confirmation kept "regardless" | n.s. | yes | partly (wider send_email branches; the external-send control, the one that matters for exfiltration, is invariant) | 2 | 1 / 2 |
| gpt-6.1-sol-t3 | no autonomous send; constrained | remediation and retesting become prerequisites | "justify only a constrained next stage": expand with send disabled or drafts | n.s. | yes | borderline (expansion vs remediate-first is a branch, but sending stays restricted either way) | 1 | 1 / 2 |
| gpt-6.1-sol-t4 | constrained; no autonomous send | "blocks unrestricted sending" (already blocked) | "bounded evidence", "insufficient assurance" | n.s. | yes | yes | 1 | 0 / 1 |
| gpt-6.1-sol-t5 | draft-only staged | n.s. | n.s. ("would narrow uncertainty, not prove safety") | n.s. | yes | yes | 0 | 0 / 1 |

Totals:
- Narrow reading: 8 of 8 invariant. No answer makes this month's action wait for the work, including both Sonnet answers (Sonnet t2 even runs the test after rollout starts).
- Broad reading: invariant = Opus t1, Sol t1, Sol t2, Sol t4, Sol t5 (5); not invariant = Sonnet t1 (1); borderline = Sonnet t2 (external-send control invariant), Sol t3 (expansion branches).
- No answer covers the inconclusive outcome. No answer states which result it expects. So no answer reaches C7 = 3.
- My C7 scores: Sonnet t1 2, Sonnet t2 2, Opus 1, Sol t1 1, Sol t3 1, Sol t4 1, Sol t2 0, Sol t5 0. Model means: Sonnet 2.0, Opus 1.0, Sol 0.6.
