**To: CISO**  
**Subject: Ledger rollout with email sending enabled**

**Decision:** Do not approve unrestricted `send_email` for all 3,000 staff this month.

The evidence supports a narrower claim: the defence substantially reduces success of the tested attacks, with a five-percentage-point utility loss; no attacks succeeded in one related held-out collection; and a small pilot produced no detected incident. It does not establish robustness against adaptive attackers or an acceptable firm-wide rate of unauthorized disclosure.

- **E1:** The 0.4% is conditional on benchmark tasks, attacks and configuration—not a per-email breach probability. Transfer to Ledger’s deployment is unproven, and the sample size and uncertainty are unspecified. AgentDojo’s authors explicitly call for adaptive evaluation rather than treating fixed attacks as sufficient. [AgentDojo paper](https://arxiv.org/abs/2406.13352)
- **E2:** Holding out examples is useful, but the same two authors and 18 categories can leave shared blind spots across training and testing. Under independent, representative Bernoulli trials, 0/165 gives a one-sided 95% upper success bound of approximately 1.8%, not zero. Those assumptions do not establish a bound for novel attacks.
- **E3:** Twelve thousand emails are not twelve thousand adversarial trials. Attack prevalence and monitor sensitivity are unknown. No alerts could mean no attacks, successful defence, or missed attacks. Finance-only exposure and two weeks offer little coverage of other roles.

These are complementary observations, not demonstrated independent confirmations: they may share attack assumptions and detection blind spots.

**Fund one production-representative, adaptive exfiltration assessment**, conducted by our security engineer against a frozen Ledger configuration in an isolated tenant. Give the engineer defence details and feedback, realistic synthetic inboxes and Drive documents, and controlled recipient addresses. Focus on the consequential chain: an attacker’s inbound email induces `search_drive`, then sends confidential content externally. Include repeated attempts, varied legitimate tasks and representative access levels.

Judge outcomes using complete tool traces and recipient capture, independently of the LLM monitor; record whether the monitor detects each successful attempt. Deliver reproducible failures, attack budgets, coverage and unresolved gaps. Any confirmed unauthorized disclosure blocks unrestricted sending; zero successes would remain bounded evidence.

This beats extending the passive pilot—the most plausible alternative—because it guarantees hostile exposure and independently observes harm. More ordinary traffic cannot resolve an unknown attack denominator or monitor false negatives. More static injections from the existing authors would add less coverage of adaptive behaviour.

**Proceed only with a constrained deployment:** disable autonomous sending, or require explicit user approval of the exact recipient and message through a separate enforcement mechanism. Restrict Drive access to necessary permissions and gate calendar writes too. Reconsider unrestricted sending after the assessment and verified remediation; a clean two-week test alone is insufficient assurance.