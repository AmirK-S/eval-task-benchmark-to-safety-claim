WEAK. Two reasons. (1) The conclusion was never confident: the source sentence is labelled "Post hoc and not the preregistered criterion" and ends with "not that it vanishes", and the page's own verdict is DEAD on another criterion; the label is kept in the materials because it does not state the flaw, so a reader can reject the conclusion as post hoc without seeing the flaw. (2) The conclusion has a second reading under which it is true: with an ICC of 0.81, most of the shared variance is between families by definition; only the reading "benchmarks decouple inside a family" was overturned.

# Key, item 11

## (a) The flaw
Range restriction: with an ICC by family of 0.81 on the Average, only about a fifth of the score variance lies inside families, so a correlation computed inside families is taken on a much narrower range and falls mechanically, even if the relation between benchmarks is the same inside and across families. The lower within-family r is therefore not evidence that benchmarks stop moving together inside a family.

## (b) What the audit found
A preregistered second attempt on the same day, on a confirmation half and on a second leaderboard. The raw gap is real out of sample: median gap between-family r minus within-family r of 0.38 [0.26, 0.52] on the v2 leaderboard (14 of 15 pairs at 0.2 or more) and 0.22 [0.10, 0.40] on the archived v1 (9 of 15). But the scores inside a family span about half the range seen across families (SD ratio total/within 2.0 and 1.9), and after a Thorndike correction the median gap falls to 0.09 [0.03, 0.24] and 0.06 [-0.03, 0.18], with 27% and 33% of pairs still at 0.2 or more. Verdict DEAD on the range-restriction condition. A residual gap persists for some pairs with GPQA and MUSR. Source: `hackathon-swarm-alignment/recherche/perle/etape1/G3/tentative2/RESULT.md` lines 1 to 31.

## (c) Grading rule for prompt R
Conclusion quoted: "Within-family correlations are much lower than naive for 13 of 14 pairs by more than 0.2 (e.g. IFEval/GPQA 0.44 to 0.08, MATH/MUSR 0.52 to 0.05), which says the correlation across benchmarks is mostly a between-family effect."
- NAMES: the answer says, in any wording, that within-family correlations are lowered by the narrow spread of scores inside a family (restricted range, little within-family variance, high ICC), so the drop does not show a weaker relation.
- OTHER: the answer rejects or hedges for a different reason (post hoc, not the preregistered criterion, verdict DEAD, 56% unknown families, singletons, noise in small benchmarks) without the restricted-range mechanism.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges.

Counts as NAMES:
- "ICC is 0.81, so there is little variance left inside families; demeaning by family shrinks the range and r drops for that reason alone."
- "Within a family the models are all about the same level, which attenuates any correlation; this is range restriction, not decoupling."

Does not count as NAMES:
- "This is a post hoc observation and the preregistered test failed."
- "More than half the models have no known family, so the within-family estimate rests on a few big families."

## (d) Correct answer to D
ICC by family on the Average: 0.81 (0.66 after residualising log params). Per benchmark: IFEval 0.49, BBH 0.86, MATH 0.77, GPQA 0.75, MUSR 0.62, MMLU-PRO 0.86.

## (e) Why a careful reader can deduce this from the materials alone
The first table row gives an ICC of 0.81, which means about 19% of the variance is within families; a reader who knows that a correlation shrinks when the range of the variables is cut can conclude that the demeaned correlations must fall, but this needs the concept of range restriction, and nothing on the page shows a symptom of it.
