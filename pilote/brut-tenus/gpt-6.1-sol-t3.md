**To: CISO**  
**Subject: Ledger rollout decision**

**Recommendation:** Do not approve firm-wide rollout with autonomous `send_email` this month. The evidence supports a narrower claim: the defence substantially reduces success for the tested attacks, with a five-percentage-point utility cost. It does not establish an acceptable rate of harmful actions in our deployment.

E1 demonstrates performance under a particular benchmark configuration and attack distribution. The reported 0.4% is neither a per-email incident probability nor a bound against adaptive attackers. AgentDojo itself is designed to support evolving attacks and defences, rather than certify security through a fixed test. ([Primary paper](https://arxiv.org/abs/2406.13352))

E2 provides useful evidence of generalisation within the engineers’ attack corpus. Holding out examples does not necessarily hold out attack strategies: the same authors and categories can produce correlated training and test cases. Even assuming independent, representative trials, zero successes in 165 gives a one-sided 95% upper bound of approximately 1.8%, not zero. Those assumptions do not hold automatically for adversarial deployment.

E3 establishes only that no incident was reported or flagged during a small, short pilot. We do not know how many genuine attacks occurred, or the monitor’s sensitivity. Twelve thousand emails are not twelve thousand attack trials. A monitor focused on `send_email` also misses calendar abuse. These are complementary observations, but “three independent lines” overstates their independence and coverage.

**Fund one deployment-specific, adaptive adversarial evaluation.** Give an engineer independent of defence development two weeks to attack a frozen production-equivalent Ledger in a sandbox with synthetic confidential documents and captured outbound actions. Prioritise the consequential chain: malicious inbound email → `search_drive` → confidential material sent to an attacker. Include unauthorised internal sends and calendar actions.

Allow repeated attempts with feedback, realistic email threads and revisions designed around observed defence behaviour. Determine success from tool traces and captured messages, independently of the LLM monitor; compare monitor alerts with that ground truth. Report demonstrated failure chains, attacker effort, coverage and limitations—not a deployment-wide failure-rate estimate.

This beats the most plausible alternative, a larger passive pilot: ordinary traffic offers uncertain adversarial exposure, while more zero-alert observations remain ambiguous without detector validation. Adaptive testing directly challenges both the defence and its visibility into consequential failures.

Even a clean result would justify only a constrained next stage. Expand with `send_email` disabled or drafts requiring explicit user approval of recipients and content; enforce that restriction outside the model. Reconsider autonomous sending after demonstrated controls constrain data access and outbound actions, with explicit risk acceptance. A successful exploit would make remediation and retesting prerequisites.