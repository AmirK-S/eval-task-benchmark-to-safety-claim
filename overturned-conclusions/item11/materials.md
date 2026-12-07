# G3 result (6 Dec)

Preregistered claim: correcting for model family cuts the effective sample size of the Open LLM Leaderboard by more than 5x and moves or cancels at least 30% of cross-benchmark correlations. Family = root base model of each model (fine-tunes and merges are traced back to their parent); a model with no parent found forms its own singleton family.

Verdict: DEAD against the preregistered threshold (conditions b and c fail; condition a passes).

Data: the public leaderboard table, 4,576 rows, 4,575 after dropping 1 flagged row. Six benchmarks (IFEval, BBH, MATH Lvl 5, GPQA, MUSR, MMLU-PRO) plus Average.

| Quantity (main analysis, n=4,575, 3,113 families) | Value | Threshold | Result |
|---|---|---|---|
| (a) ICC by family, Average | 0.81 (0.66 after residualising log params, post hoc) | DEAD if < 0.3 | passes |
| (b) N_eff / n, DEFF = 1+(n/k-1)·ICC (preregistered) | 0.72 (DEFF 1.38) | DEAD if > 0.5 | fails |
| (b') same with size-weighted cluster size (secondary) | 0.096 (DEFF 10.4) | | would pass |
| (c) share of the 14 pairs with naive r above 0.4 that lose p<0.05 or move > 0.2 (family-mean r) | 0 / 14 = 0% | DEAD if < 15% | fails |

ICC per benchmark: IFEval 0.49, BBH 0.86, MATH 0.77, GPQA 0.75, MUSR 0.62, MMLU-PRO 0.86.
Drop unknown-family models (n=2,025, 563 families): ICC 0.82, N_eff/n 0.32, pairs affected 0/15.
Shuffled family labels (200 permutations): ICC mean -0.002 (max 0.054), N_eff/n 1.00, pairs affected 0. Control behaves.
Pair correlations: naive vs family-mean r differ by at most 0.03; cluster-robust p-values all below 1e-8.

## Main doubt

Verdict (b) depends on the preregistered choice of average cluster size. The leaderboard is a few huge families (Qwen2.5-0.5B 118 models, Llama-3.1-8B 95, ...) plus 2,500+ singletons. Averaging over clusters hides the big ones; the size-weighted design effect gives N_eff/n of 0.10. Condition (c) fails under either reading: the headline correlations do not move when family is accounted for at the family-mean level. Post hoc and not the preregistered criterion: within-family correlations (family-demeaned) are much lower than naive for 13 of 14 pairs by more than 0.2 (e.g. IFEval/GPQA 0.44 to 0.08, MATH/MUSR 0.52 to 0.05), which says the correlation across benchmarks is mostly a between-family (size/base quality) effect, not that it vanishes.

## Deviations from the preregistration

- Unknown family defined as: no parent found, singleton, not a pretrained type: 2,550 models (56%).
- Cluster-robust test implemented by hand; the mixed-model cross-check was not run.
- The 6 benchmarks give 15 pairs; main has 14 with r above 0.4 (IFEval/MUSR is 0.34).
