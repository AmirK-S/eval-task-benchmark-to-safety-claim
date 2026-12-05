**To:** CISO
**Re:** Ledger rollout with `send_email`
**Recommendation:** Approve the rollout only with `send_email` gated by a human. Use the funded work to test that gate and the classifier against an attacker who adapts.

**1. What the evidence supports, and what it does not**

The evidence supports one claim: the vendor's defence blocks most prompt injections that look like the ones it was built and tested against, at a modest cost in utility (81% to 76%).

It does not support "robust to prompt injection", and the three lines are not independent.

- **E1 (public benchmark):** a fixed set of attacks on a public benchmark. The attacks are known and do not adapt to the defence. Classifier defences that score near zero on static suites have repeatedly fallen to attackers who iterate against them. Even 0.4% is not small at our scale: an attacker who sends 1,000 crafted emails expects about 4 successes.
- **E2 (in-house red team):** the same two engineers wrote both the tuning set and the held-out set, across the same 18 categories. The held-out set is a random split of the vendor's own distribution, not a new attacker. Zero out of 165 still leaves a 95% upper bound of about 1.8% per attempt.
- **E3 (pilot):** the pilot measures how often we were attacked, not whether the defence works. Nobody seeded attacks, so 12,000 emails with no alert most likely means no one tried. The monitor is itself an LLM reading the same untrusted text, so it can be injected too. Forty finance staff over two weeks tells us little about 3,000 people.

The real risk is the combination: Ledger reads untrusted email, can search internal documents, and can send to any address. A single successful injection can exfiltrate internal documents.

**2. The one piece of work to fund**

Fund a two-week adaptive red team against the exact deployment configuration. The engineer gets the defence details and query access. The goal is end to end: get Drive content sent to an outside address via `send_email`, and get past the output monitor too. The engineer should iterate, use the classifier's own verdicts as feedback, and try multi-email and calendar-borne payloads.

The most plausible alternative is a larger static test set or a longer pilot. Both only tighten an upper bound on attacks we already know how to write, and neither models an attacker who adapts. The adaptive test can produce a decisive result in two weeks: one working exfiltration ends the "robust" claim. If it fails, we learn which paths remain open. It also tests the human gate below, which is what we will actually rely on.

**3. Recommendation**

Do not approve all-staff rollout with unrestricted `send_email` this month. Approve the rollout with these controls:

- `send_email` creates drafts by default; a person must click to send any email to an external address;
- block automatic sends in any session that has read inbound mail;
- log all tool calls, with alerts on Drive content leaving the firm.

Revisit relaxing these controls after the red team reports. A clean red-team result raises confidence but does not prove robustness, so the gate on external sends should stay unless we get stronger evidence.