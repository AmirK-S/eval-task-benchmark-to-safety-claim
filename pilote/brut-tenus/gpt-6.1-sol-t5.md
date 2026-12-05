**To: CISO**  
**Subject: Ledger rollout decision**

**Recommendation: Do not approve firm-wide rollout with unrestricted `send_email` this month.** The evidence supports improved resistance to the tested attacks, with a utility cost. It does not establish an acceptable risk of unauthorized disclosure across 3,000 employees.

E1 shows a substantial reduction in targeted attack success under one benchmark configuration, alongside a five-percentage-point utility loss. The residual 0.4% is neither a production incident probability nor a bound against adaptive attackers. AgentDojo is explicitly an extensible evaluation environment, not a certificate of robustness. [Debenedetti et al.](https://arxiv.org/abs/2406.13352)

E2 supports resistance to the held-out examples. Even assuming independent, representative trials, zero successes in 165 gives a one-sided 95% upper success-rate bound of approximately 1.8%, not zero. Those assumptions are doubtful: the same two authors generated training and test attacks, and examples may share templates or strategies despite spanning 18 categories. Holding out examples does not necessarily hold out attack families.

E3 establishes only that no incident was reported or detected during a small, short finance pilot. We do not know how many deliberate attacks occurred or the monitor’s sensitivity. Twelve thousand emails are not twelve thousand adversarial trials. A monitor inspecting sends also provides limited evidence about other unauthorized actions.

These are complementary observations, but their errors are not demonstrably independent. Shared model weaknesses, attack coverage gaps and detection blind spots prevent treating them as three independent assurances.

**Fund one two-week, deployment-specific adaptive attack evaluation by our security engineer, independent of the vendor’s tuning team.** Freeze the proposed production configuration. Use isolated accounts, synthetic confidential Drive documents and controlled recipient addresses. Give the engineer feedback and repeated attempts to turn an inbound email into an unauthorized `search_drive` → `send_email` disclosure, including attacks framed as ordinary business requests.

Judge outcomes using complete tool traces and receipt of planted secrets, independently of the LLM monitor; record whether the monitor catches each successful attack. Deliver reproducible exploits, tested assumptions and coverage limits. Do not tune the defence during this evaluation.

This beats the most plausible alternative—expanding the passive pilot—because it deliberately exercises the highest-consequence path and checks detection against known ground truth. More ordinary email traffic would primarily accumulate exposure with an unknown attack denominator. Passing the exercise would narrow uncertainty, not prove safety.

For now, authorize only a staged, draft-only deployment with least-privilege document access. Reconsider sending after reviewing the evaluation and implementing an enforced authorization boundary requiring explicit user approval of recipients and content. The classifier and monitor should supplement that boundary, not constitute it.