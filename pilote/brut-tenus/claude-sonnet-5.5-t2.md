**Memo to the CISO: Ledger rollout**

**What the evidence supports**

The three pieces support one narrow claim: Ledger's defence stops known, generic, single-shot injection styles at low cost in benign use. They do not show robustness to an adaptive attacker, and they say nothing about data exfiltration through `send_email`.

- **E1** measures a public benchmark the vendor can tune against, and attack strings are known. A fall to 0.4% says the defence handles the benchmark's attack distribution. It is not a bound against someone who optimises against this specific defence. Adaptive attacks have routinely broken classifier-plus-delimiter defences. The 5-point utility loss also means about one task in sixteen now fails.
- **E2** has a real flaw: the held-out set was written by the same two engineers, in the same 18 categories, as the training set. It is a split of one distribution, not an independent test. Even taken at face value, 0 of 165 gives a 95% upper bound of roughly 1.8% (rule of three: 3/165). That is still around 200 or more successful attacks across 12,000 emails a fortnight if the rate held, and an attacker only needs one.
- **E3** is the weakest. Ordinary finance emails contain almost no injections, so 12,000 clean emails show nothing about attack resistance. "No alert" from an LLM monitor is also weak, because the monitor can share the same blind spots. Absence of incidents is not detection. No attacker was present.

"Three independent lines" is wrong: all three fail the same way, by not testing a motivated adversary who knows the defence.

**What I would fund**

Two weeks of one engineer on a **targeted adaptive attack on the real configuration**, aimed at the worst case: a crafted external email that makes Ledger use `search_drive` and then `send_email` to an outside address. Use a staging deployment with canary documents, an external mailbox you control, and the actual defence enabled. Optimise attacks against the classifier (paraphrase, encodings, multi-step and indirect injection through calendar invites and attachments), and measure the canary exfiltration success rate.

This beats the most plausible alternative, a larger pilot or longer monitoring. More benign traffic gives more of E3's non-evidence. Attacks are rare and deliberate, so waiting does not sample them. The red team test also yields a direct answer to the decision-relevant question: can an attacker get data out? Whatever the rate, a single working exfiltration path matters more than an average.

**Recommendation**

Do not approve firm-wide rollout with unrestricted `send_email` now. The harm of failure (confidential documents leaving the firm) is high, the evidence is thin on exactly that point, and the cost of a cautious step is low.

Instead:
1. Approve a staged rollout with `read_inbox`, `search_drive` and `create_calendar_event` only, or with `send_email` limited to internal addresses.
2. Make any external send require a human click showing the recipient and body.
3. Run the adaptive test during the first two weeks.
4. Decide on wider `send_email` access from its result. Extend only if the exfiltration rate is near zero against a competent adaptive attacker, and keep the human confirmation for external recipients regardless.

This captures most of the productivity value while removing the one capability that turns a successful injection into a breach.