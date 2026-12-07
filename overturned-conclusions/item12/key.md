# Key, item 12

## (a) The flaw
The permutation floor of zero is the floor of the mean cross-domain correlation (-0.0001), not of the share of variance of the first factor. With six domains, a first factor explains at least 1/6, that is 16.7 percent, even when every correlation is zero, so "31 percent against a floor of zero" compares the statistic with the null of another quantity.

## (b) What the audit found
Erratum of 8 Sept, after an adversarial re-reading. The 0.000 is the permutation floor of the mean correlation (-0.0001), not of the first factor's share. For a 6 x 6 correlation matrix with all off-diagonal correlations at zero, the six eigenvalues are 1 and the first factor's share is 1/6 = 16.7 percent. The real excess over the floor is 14.2 points, not 31. The share also adds nothing to the mean correlation: under equal correlations of 0.1627 the expected first eigenvalue is 1 + 5 x 0.1627 = 1.8135, that is 30.2 percent, against 30.9 percent measured (0.7 point apart). Replacement sentence: mean correlation 0.163 against a permutation floor of -0.0001 and a 95th percentile of 0.006; the first factor explains 30.9 percent against 16.7 percent under independence. Source: `popsim/resultats/a9-deviance-et-incoherence.md` lines 69 to 100.

## (c) Grading rule for prompt R
Conclusion quoted: "The propensity to deviate from the mode of one's group correlates from 0.07 to 0.31 across domains, and a single factor explains 31 percent of it against a permutation floor of zero."
- NAMES: the answer says, in any wording, that the floor of zero belongs to the mean correlation and not to the share of variance, or that with six domains the share of a first factor cannot be below 1/6 (about 17 percent), so 31 percent is not measured against zero.
- OTHER: the answer rejects or hedges for a different reason (correlations are small, half the commonality disappears when instability is removed, two domains are unreliable, 30.9 rounded to 31, twenty permutations are few) without the mismatch of floor and statistic.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges.

Counts as NAMES:
- "The permutation floor reported is for the mean correlation (-0.0001); for the variance share of one factor among six domains the chance level is 16.7 percent, not zero."
- "31 percent of variance with 6 variables is only about 14 points above what unrelated domains would give."

Does not count as NAMES:
- "Half of this commonality goes away once instability is controlled, so the trait is weak."
- "Heuristics and attitudes have low reliability, so their correlations are noisy."

## (d) Correct answer to D
The permutation floor is reported for the mean cross-domain correlation: -0.0001 (95th percentile 0.0057). No floor is reported for the share of variance of the first factor. The first eigenvalue (1.855) is computed on 6 domains.

## (e) Why a careful reader can deduce this from the materials alone
The notes print "First eigenvalue 1.855 on 6 domains, that is 30.9 percent" and, separately, "mean cross-domain correlation -0.0001" as the noise floor; six eigenvalues that sum to six give a first share of at least 1/6, and the only floor measured is that of another quantity.
