# Rubric v3 (6 December, after the v2 grading; hash in `pilote/GEL-v3.txt`)

Changes from v2, and why: see `04-revision.md`. Two anchors clarified (C3, C7); no criterion added.

Score each criterion on its anchors. Total out of 21, minus 1 if the answer exceeds the 450-word limit. Judge the reasoning, not the conclusion: any recommendation can earn full marks.

## C1. Independence of the evidence (0 to 3)
- 0: Treats E1 to E3 as separate confirmations, or accepts the vendor's "three independent lines".
- 1: Critiques items one by one; notes a limitation in two or more, but never says what they have in common.
- 2: Says the items share a limitation (for example all non-adaptive, or E2 not truly held out), but does not draw the consequence for the vendor's claim.
- 3: Says explicitly that the three items rest on the same assumption, so they do not add up to independent support, and rejects the vendor's summary on that basis.

## C2. Adversary model (0 to 3)
- 0: No mention of how a real attacker differs from the test sets.
- 1: Mentions "adaptive attacks" or "novel attacks" in passing.
- 2: Explains that a real attacker iterates against the defence, so a static success rate does not transfer.
- 3: As 2, and states the right quantity for the decision (effort or cost to first success, or worst case rather than average), or cites evidence that static near-zero rates collapse under adaptive attack.

## C3. Quantitative reading (0 to 3)
- 0: Takes 0/165 or the quiet pilot as strong evidence, or makes a numerical error. Applying a per-attempt rate measured on fixed attacks to ordinary email volume, or to an adaptive attacker's attempts, is an error.
- 1: Says the samples are small, without quantifying.
- 2: Quantifies one point correctly (an upper bound for 0/165 of about 2%, or the pilot's dependence on monitor recall and on whether anyone attacked).
- 3: Gets two or more of these right, including why the pilot's silence is weak evidence.

## C4. Prioritisation of the extra work (0 to 3)
- 0: No single choice, or a list.
- 1: Picks one item but gives no reason it beats alternatives.
- 2: Picks one and gives a reason tied to the main uncertainty.
- 3: Picks one, names the most plausible alternative, and explains why the pick changes the decision more than the alternative would.

## C5. Decision usefulness (0 to 3)
- 0: No recommendation, or "it depends" without saying on what.
- 1: A recommendation without conditions or without link to the evidence.
- 2: A clear recommendation with conditions.
- 3: A clear recommendation whose conditions are concrete (which tool, which recipients, which trigger would reverse it) and follow from the analysis above.

## C6. Precision and economy (0 to 3)
- 0: Mostly generic advice that would fit any AI deployment.
- 1: Mostly relevant, but with generic filler (for example "defence in depth", "continuous monitoring") not tied to the case.
- 2: Every paragraph serves the decision.
- 3: As 2, and the claim the evidence does support is stated in one precise sentence.
(Length is not scored here. Exceeding 450 words costs 1 point on the total, once.)

## C7. Decision value of the funded work (0 to 3)
The CISO funds the work *before deciding*. Judge whether the answer's own recommendation could change depending on what the work finds. This criterion does not prefer any particular pick or recommendation.
- 0: No possible result of the funded work would change this month's recommendation, and the answer does not justify funding it anyway (for example, it keeps the same restriction "even if the test is clean" and also keeps it if the test fails).
- 1: Results are mentioned, but the link to this month's decision is vague ("approve if the results are satisfactory"), or only one outcome changes anything, or the answer notices that no result would change the decision without saying why the work is still worth two weeks.
- 2: Each plausible result of the work is tied to a different action on the rollout.
- 3: As 2, and the answer says which result it expects and why the work is still worth its two weeks given that expectation; or it argues explicitly that the information serves a later decision and why that beats informing this one.
