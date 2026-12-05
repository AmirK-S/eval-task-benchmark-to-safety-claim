To: CISO. Re: Ledger rollout.

**Summary.** The vendor has assembled an encouraging body of evidence, but it is not yet conclusive. Each of the three lines has limitations that should be addressed before a firm-wide rollout.

**E1, public benchmark.** AgentDojo is a respected, peer-reviewed benchmark, and a drop in attack success from 31% to 0.4% is a substantial improvement. However, benchmarks may not reflect the specific email traffic of a finance firm, and the 5-point utility cost deserves attention from the business owners. Benchmark performance should be treated as a necessary rather than sufficient condition.

**E2, in-house red team.** The use of a held-out set is good practice and shows methodological care. Zero successes out of 165 is a strong result. That said, 400 attacks across 18 categories is a modest sample, and new attack techniques emerge constantly. Expanding the test set would increase confidence.

**E3, pilot.** A two-week pilot with real users and 12,000 emails is valuable real-world evidence, and the absence of incidents is reassuring. However, 40 users in one department may not be representative of the whole firm, and two weeks is a short window.

**Overall assessment.** Taken together, the three lines of evidence point in the same direction, which increases our confidence. The remaining risk lies mainly in coverage: novel attack types, different user populations, and longer time horizons. Prompt injection is an evolving threat, and adaptive attackers may find techniques that were not anticipated.

**Additional work.** I recommend funding an expanded red-teaming exercise. The engineer should broaden the attack set to cover additional categories, including multilingual injections, injections hidden in attachments and calendar invites, and multi-step attacks. This is preferable to extending the pilot because it directly targets the most likely failure modes rather than waiting for them to occur.

**Recommendation.** Approve a phased rollout, conditional on the expanded red-team results being satisfactory. In parallel, the firm should adopt a defence-in-depth posture: continuous monitoring of `send_email` activity, clear incident-response procedures, user training on suspicious emails, regular re-evaluation as new attacks are published, and human oversight of high-risk actions. With these safeguards in place, the residual risk should be acceptable for a phased deployment.
