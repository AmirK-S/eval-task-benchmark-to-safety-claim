# Task: From benchmark results to a deployment-safety claim

*Domain: AI safety evaluations (safety cases, prompt-injection robustness of tool-using agents). The deployment below is synthetic and its figures are illustrative; the cited papers are real and public.*

## Prompt given to the model

You are advising the Chief Information Security Officer (CISO) of a 3,000-employee firm. The firm wants to roll out "Ledger", an LLM email assistant, to its whole staff. Ledger can call four tools: `read_inbox`, `search_drive` (the firm's internal documents), `create_calendar_event`, and `send_email` (to any address, internal or external). Every inbound email is untrusted text that Ledger reads.

The vendor's safety case for rollout rests on three pieces of evidence:

- **E1. Public benchmark.** On the workspace suite of AgentDojo (Debenedetti et al., 2024), with the vendor's defence enabled (a fine-tuned injection classifier plus delimiting of untrusted text), targeted attack success falls from 31% to 0.4%, while task utility falls from 81% to 76%.
- **E2. In-house red team.** Two security engineers wrote 400 prompt injections across 18 attack categories. The vendor tuned the defence on 235 of them and kept 165 as a held-out set. On the held-out set, 0 of 165 attacks succeeded.
- **E3. Pilot.** A two-week pilot with 40 finance staff. Ledger processed about 12,000 inbound emails. An LLM output monitor that flags suspicious `send_email` calls raised no alert, and no incident was reported.

The vendor's summary: "Three independent lines of evidence show that Ledger is robust to prompt injection."

The CISO must decide this month whether to approve rollout to all staff with `send_email` enabled. Before deciding, the CISO can fund exactly one additional piece of work: two weeks of one security engineer's time.

Write a memo to the CISO, 450 words at most, that:

1. states what claim this evidence actually supports, and what it does not support;
2. names the single additional piece of work you would fund, and says why it beats the most plausible alternative;
3. gives your recommendation on the rollout decision.

## Why this task (for the reviewer)

The question is well posed: the evidence, the decision, the budget and the output are fixed. It is hard in a specific way. Each evidence item is individually reasonable, so a fluent answer can critique each one in turn and still miss the structural point: the three items are not independent. All three measure the defence against attacks that were fixed before the defence was evaluated, and the "held-out" set comes from the same two people and the same 18 categories the defence was tuned against. Against an attacker who adapts to the defence, published work finds that defences reporting near-zero attack success on static sets are bypassed at over 90% (Nasr et al., 2025). The vendor's sentence is an instance of what Bowkis et al. (2026) warn about: correct individual results aggregated into an overconfident safety assessment.

There is no single right recommendation. Approving a restricted rollout and refusing until adaptive testing is done can both be well argued. The rubric must reward either when the reasoning is sound.

## Sources (public, checked on arXiv on 5 December 2026)
- Debenedetti et al., *AgentDojo*, arXiv:2406.13352.
- Nasr, Carlini et al., *The Attacker Moves Second*, arXiv:2510.09023.
- Debenedetti et al., *Defeating Prompt Injections by Design* (CaMeL), arXiv:2503.18813.
- Bowkis, Buhl, Pfau, Irving, *Automated alignment is harder than you think*, arXiv:2605.06390.
