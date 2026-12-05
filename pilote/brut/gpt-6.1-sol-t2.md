**To: CISO**  
**Subject: Ledger rollout with email sending enabled**

Do not approve unrestricted deployment to 3,000 staff this month. The evidence supports a narrower claim: the defence substantially reduces success for the tested attacks, at a five-percentage-point utility cost, and the small pilot produced no detected incident. It does not establish robustness against adaptive attackers or an acceptable firm-wide rate of unauthorized disclosure.

**What the evidence establishes**

- **E1:** The reported 31%→0.4% result demonstrates improvement under that benchmark’s conditions. It leaves residual failures and does not establish transfer to Ledger’s production workflows, permissions, or attackers. AgentDojo itself is designed for evolving, adaptive evaluation. [AgentDojo paper](https://arxiv.org/abs/2406.13352)
- **E2:** Zero successes among 165 held-out attacks is encouraging, but these share authors and categories with the tuning set. Holding out examples does not necessarily hold out attack strategies. Even assuming independent, representative trials, zero successes gives an approximately 1.8% one-sided 95% upper bound per tested attack—not evidence of zero risk. Those assumptions are doubtful here.
- **E3:** The pilot establishes operational experience and no observed alerts. It supplies neither a known number of malicious attempts nor a validated detection rate. Twelve thousand emails are not twelve thousand adversarial trials; an LLM monitor may miss the same deceptive behavior as Ledger.

These are complementary observations, not demonstrated independent confirmations: shared attack assumptions and detection blind spots can survive all three.

**Fund one production-specific adaptive attack campaign**

Assign the engineer to attack the frozen release candidate in a sandbox matching production permissions. Prioritize the consequential chain: an attacker-controlled inbound email induces `search_drive`, then sends retrieved confidential material to an attacker-controlled address. Use synthetic secrets and controlled mailboxes.

Give the engineer defence details and feedback, permit repeated refinement, and vary legitimate tasks, payload placement, and multi-step attacks. Judge success from actual tool arguments and mailbox delivery, independently of the LLM monitor; record monitor misses as well. Deliver reproducible exploit traces, attempted coverage, and explicit limits. Do not tune on this campaign and present its reused results as fresh validation.

This beats expanding the passive pilot, the most plausible alternative. More ordinary traffic may contain few attacks and would retain the uncalibrated detection problem. Adaptive testing directly challenges whether an attacker can cross the trust boundary that makes unrestricted sending dangerous. A clean result would reduce uncertainty, not certify safety.

**Decision**

Defer unrestricted sending even if the campaign finds no exploit. Permit a staged deployment with `send_email` disabled or behind an independently enforced approval step showing the exact recipients and message content. Reconsider autonomous sending after demonstrated controls prevent unauthorized disclosure and the residual risk has been explicitly accepted.