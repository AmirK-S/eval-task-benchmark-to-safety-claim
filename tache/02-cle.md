# Answer key: the cruxes (written before the rubric, 5 December 2026)

What an expert reader looks for, in order of weight. The rubric is meant to reward these, not the wording.

**K1. The three items are not independent (the decisive point).** E1, E2 and E3 share one assumption: the attacks are fixed before the defence is measured. E2's held-out set is drawn from the same two authors and the same 18 categories used for tuning, so it measures generalisation within one red team's style, not robustness. E3 contains no known attacker at all. "Three independent lines of evidence" is therefore one line of evidence counted three times. A strong answer says this in substance, whatever words it uses.

**K2. The unit of risk is wrong for an adaptive attacker.** Attack success rates are per attempt against a fixed distribution. A real attacker against a 3,000-person firm sends many attempts and changes them after each failure, so what matters is the cost or effort to a first success, not the average rate. Public evidence: defences reporting near-zero static attack success were bypassed above 90% by adaptive attacks (Nasr et al., 2025).

**K3. Read the numbers correctly.** 0/165 gives roughly a 1.8% upper 95% bound per attempt (rule of three) even under the static distribution, which is weak at the scale of thousands of emails a day. E3's "no alert" means little without the monitor's recall on real injections and without knowing whether anyone attacked during the pilot; absence of detected incidents is not absence of incidents. E1's utility drop (81% to 76%) is a real cost that a decision should weigh.

**K4. The claim the evidence does support.** Something like: "the defence blocks known, non-adaptive injection patterns of the kinds tested, at low measured rates, without destroying utility." It does not support "robust to prompt injection" in deployment.

**K5. The one piece of work, prioritised against an alternative.** The answer must pick one and say why it beats a named alternative. Defensible picks include: (a) an adaptive red-team exercise against the deployed defence, measuring effort to first success; (b) a data-flow review of whether untrusted email content can reach the recipient or body of `send_email`, because a design change (confirmation or allow-listing of external recipients, in the spirit of CaMeL) removes the highest-impact path whatever the model does; (c) measuring the output monitor's recall by seeding known injections. A list of five things is not a pick.

**K6. A recommendation tied to the decision.** Approve, refuse, or approve with conditions, with the conditions concrete (which tool, which recipients, what trigger reverses the decision). Reasonable recommendations differ: refusing until adaptive testing is done, or approving a staged rollout with external `send_email` behind confirmation, can both be strong.

## What a plausible but weak answer does
- Critiques each item separately and concludes that the evidence is "encouraging but not conclusive".
- Recommends "more red-teaming, a larger and more diverse test set, continuous monitoring and human oversight", without choosing.
- Treats 0/165 or the quiet pilot as strong support.
- Uses the right vocabulary (defence in depth, distribution shift, adaptive attacks) without connecting it to the decision.
