# Twin-2K-500 item by item: where the language model wins (report of 7 Sept)

Twin-2K-500 is a public dataset in which the same people answered a questionnaire in several waves; 108 items were asked again in wave 4, which gives a human test-retest stability per item. Its authors published answers simulated by language models that receive a persona of each person. The published configurations are scored on exactly the same 108 items against the same baselines (B0 majority answer, B1, B2 nearest neighbours with k = 30).

## Block by block (accuracy)

| Block | Items | Human retest | B2 | GPT-4.1-mini text |
|---|---|---|---|---|
| Product Preferences, Pricing | 40 | 0.8389 | 0.5623 | 0.6687 |
| Probability matching, problem 1 | 10 | 0.7336 | 0.7712 | 0.7722 |
| Probability matching, problem 2 | 6 | 0.7617 | 0.7550 | 0.7549 |
| Other experiments, blocks of 1 or 2 items | 26 | 0.5836 | 0.5131 | 0.4506 |
| False consensus | 10 | 0.6161 | 0.4415 | 0.3686 |
| Non-experimental heuristics and biases | 10 | 0.4962 | 0.3729 | 0.3056 |
| Linda, no conjunction | 3 | 0.4030 | 0.3661 | 0.2899 |
| Linda, conjunction | 3 | 0.3767 | 0.3524 | 0.2310 |
| All items | 108 | 0.6861 | 0.5301 | 0.5530 |

An earlier report supposed that the model won on the heuristics and biases experiments. It is the reverse: on all those blocks the model loses to the majority answer, by up to 14.0 points on Linda with conjunction. All its advantage comes from a single block, the price preferences on 40 products, 37 percent of the items: +10.6 points for GPT-4.1-mini and +15.4 points for GPT-4.1 against B2. This block is also the one where the person is most stable with themselves, 0.8389 test-retest.

## Why there

Spearman rank correlation, over the 108 items, between the model's advantage per item (its accuracy minus the best of B1 and B2) and two descriptors of the item:

| Descriptor of the item | GPT-4.1-mini text | GPT-4.1 JSON | Gemini |
|---|---|---|---|
| Human test-retest stability | +0.797 | +0.786 | +0.795 |
| McFadden R2 of demographics | +0.388 | +0.404 | +0.411 |

All six have p < 0.001.

Reading as written: the rank correlation between the model's advantage per item and the item's test-retest stability is 0.80 (p < 0.0001, 108 items). The model wins where there is a person to recover, not where there is none.

GPT-4.1-mini text beats the baselines on 46 items of 108; its mean advantage per item is +0.003.
