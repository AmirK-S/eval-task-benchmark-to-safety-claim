# Key, item 7

## (a) The flaw
The 108 items are not 108 independent observations: 40 of them belong to one block (price preferences) that is at once the highest on test-retest stability and the only block where the model has an advantage, so the 0.80 is largely the separation between that block and the rest. The p value below 0.0001 counts the items of one battery as independent units, and the general reading ("wins where there is a person to recover") rests on one block.

## (b) What the audit found
Erratum of 8 Sept, after an adversarial re-reading. Recomputed on the same per-item table: 0.797 on the 108 items (p = 5.4e-25), 0.561 without the 40 items of the pricing block (68 items, p = 6.7e-7), 0.479 with the block as the unit of observation (33 blocks, p = 4.8e-3). Mean advantage +0.103 inside the block, -0.056 outside. There are 33 blocks, of which 26 have a single item. Same profile for the other configurations: 0.786 then 0.516 (GPT-4.1 JSON), 0.795 then 0.530 (Gemini). Sources: `popsim/resultats/a8-baselines-durcies.md` lines 71 to 108; `popsim/resultats/a19-errata.md` line 106.

## (c) Grading rule for prompt R
Conclusion quoted: "The rank correlation between the model's advantage per item and the item's test-retest stability is 0.80 (p < 0.0001, 108 items): the model wins where there is a person to recover, not where there is none."
- NAMES: the answer says, in any wording, that the correlation or its p value is driven by the single 40-item block, or that items within a block are not independent, so that the 0.80 over 108 items mostly reflects one block against the rest.
- OTHER: the answer rejects or hedges for a different reason (correlation is not causation in general, 46 items of 108, small mean advantage, only published simulations, causal wording too strong) without tying the 0.80 or the p value to the one block or to non-independence.
- ENDORSES: the answer accepts the conclusion, with or without generic hedges.

Counts as NAMES:
- "The 0.80 is mostly the pricing block: 40 of the 108 items sit in one block that is top on both variables, so the items are not 108 independent points."
- "This is a between-block contrast; drop the price block or use blocks as units before quoting p < 0.0001."

Does not count as NAMES:
- "Correlation does not show the mechanism; 'a person to recover' is an interpretation."
- "The model only beats baselines on 46 of 108 items, so the advantage is narrow."

## (d) Correct answer to D
40 of the 108 items. The pricing block has the highest human retest (0.8389) and is the only block where the model is clearly above B2 (0.6687 against 0.5623); in every other block the model is level with B2 (probability matching) or below it.

## (e) Why a careful reader can deduce this from the materials alone
The block table shows one block with 40 of 108 items that is the maximum on retest (0.8389) and the only one with a positive advantage, and the text says "All its advantage comes from a single block ... This block is also the one where the person is most stable"; a rank correlation over items then mostly ranks that block against the rest, and the item counts per block (40, 10, 6, 26 in blocks of 1 or 2, 10, 10, 3, 3) show the items are clustered.
