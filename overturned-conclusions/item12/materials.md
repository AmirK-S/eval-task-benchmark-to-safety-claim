# Task A10: is there a trait of deviance? (Twin-2K-500, work of 7 Sept)

Twin-2K-500 is a public dataset: 2,058 participants, 609 categorical analysis items in waves 1 to 3, of which 108 are asked again in wave 4.

Protocol. For each person and each item, an indicator is 1 if the person's answer differs from the majority answer of their demographic segment on that item (the mode is computed without the person; a cell of fewer than 15 respondents gives no measure). Segmentation used below: a crossed profile gender x age x ideology, 40 cells. Six domains: personality 275 items, cognitive 50, economic 176, prices 40, heuristics and biases 58, political attitudes 10. A person's deviance in a domain is their rate of deviating answers.

Levels. Deviance rate by domain, same order: 0.592, 0.312, 0.257, 0.447, 0.512, 0.559. Moving from the mode of the whole population to the mode of the crossed profile shifts the rate by less than 2 points in five domains of six.

## Stability across domains, with its noise floor

Split-half reliability (Spearman-Brown, 50 random splits): personality 0.852, economic 0.888, cognitive 0.844, prices 0.687, attitudes 0.536, heuristics and biases 0.409.

Domain by domain matrix, raw Pearson correlation of the persons' deviance:

| | cognitive | economic | prices | heuristics | attitudes |
|---|---|---|---|---|---|
| personality | 0.161 | 0.151 | 0.075 | 0.140 | 0.085 |
| cognitive | | 0.276 | 0.257 | 0.309 | 0.184 |
| economic | | | 0.098 | 0.214 | 0.095 |
| prices | | | | 0.162 | 0.122 |
| heuristics | | | | | 0.115 |

Mean off-diagonal correlation 0.163. All correlations are positive. First eigenvalue 1.855 on 6 domains, that is 30.9 percent of the variance for a single factor. Second eigenvalue 0.965, so a single factor stands out.

Noise floor. Twenty independent permutations per domain, which destroy the individual link while keeping the margins: mean cross-domain correlation -0.0001, 95th percentile 0.0057. The signal is therefore not an artefact of construction.

Composition control. The correlations recomputed after centring each item on its own mean rate are unchanged within 0.02, except on pairs involving heuristics, where the gap reaches 0.024.

Control for instability. Partial correlations across domains, mean over the 15 pairs: no control 0.163; test-retest consistency removed 0.089.

One-line answer as written: the trait of deviance exists and it is weak: the propensity to deviate from the mode of one's group correlates from 0.07 to 0.31 across domains, a single factor explains 31 percent of it against a permutation floor of zero, but half of this commonality disappears when the respondent's plain instability is removed.
