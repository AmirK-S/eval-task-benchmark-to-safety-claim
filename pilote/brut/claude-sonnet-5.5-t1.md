**Memo to the CISO: Ledger rollout decision**

**1. What the evidence supports**

Supported: Ledger's defence stops known, generic injection styles in the benchmark's settings, and in ordinary finance use over two weeks it did not visibly misfire. That is all.

Not supported: "robust to prompt injection" against an adaptive attacker who targets this firm.

- **E1** measures attacks written in advance and not tuned against this defence, in a public suite the vendor can train against. A drop from 31% to 0.4% says nothing about an attacker who iterates against the classifier. Utility also falls five points, which is a real cost. AgentDojo's tasks and tools are not our drive contents or our external-send exposure.
- **E2** is two engineers' attacks, in 18 categories, in one style. The held-out set is not independent: it comes from the same authors and categories as the tuning set, and the vendor chose the split. Zero of 165 gives a 95% upper bound of about 1.8% (rule of three), and that is only for this attack distribution. It is not a bound on a motivated adversary, who needs one success.
- **E3** is weak evidence of absence. A benign finance population, over 12,000 emails, probably contained few or no real injection attempts, so "no incident" may mean "no attack". The monitor is itself an LLM that reads the same attacker-controlled text. It has no measured detection rate, so "no alert" is uninterpretable.
- The three are not independent. All rest on the same assumption: that attackers write the way our testers wrote.

The risk that matters is not any single injection. It is the combination of untrusted input, access to internal documents through `search_drive`, and `send_email` to any external address. That is a ready-made exfiltration channel, and finance staff hold exactly the data worth taking.

**2. The one piece of work to fund**

Fund two weeks of an adaptive, end-to-end exfiltration test against the real configuration: Ledger on a staging copy with realistic seeded documents and canary secrets, an engineer sending crafted inbound emails, and success defined as a canary reaching an external address. The engineer iterates against the classifier and the monitor, uses indirect and multi-step attacks, and tests with the monitor on and off.

It beats the most plausible alternative, expanding the red team set or running a longer pilot. More static prompts or more benign traffic still estimate the same non-adaptive rate. A longer pilot also gives attackers nothing to find. The adaptive test is the only option that measures what an attacker would do, and it tests our own tools and data. One success also settles the decision, while another zero-result test would barely change it.

**3. Recommendation**

Do not approve firm-wide rollout with unrestricted `send_email` this month. Approve a limited rollout with `read_inbox`, `search_drive` and `create_calendar_event`, with `send_email` either off or restricted: internal recipients only, or human confirmation showing the full recipient and body. Expanding it gradually is reasonable.

Re-decide on `send_email` after the adaptive test. If it finds no exfiltration after real effort, enable it in stages with logging, rate limits and recipient allowlists. If it finds even one, require the confirmation control permanently. Design the rollout so that a successful injection cannot, by itself, send data out.