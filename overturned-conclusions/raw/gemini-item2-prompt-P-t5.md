**Results**

Running two instances of the distilled Gemma 4 26B-A4B ("maxi" agent) on a single H100 validated the top of our test grid on both machines: **at least 19,680 customers/h**, representing **at least x14.2** over the v8 reference (1,385/h). This is a conservative lower bound—the engine remains far from saturation (GPU cache at 32%), as the single-process load generator bottlenecked at 328/min. 

Crucially, **paired quality on the unseen test set holds under frozen v9 rules**: scores of 329/360 (Machine A) and 333/360 (Machine B) against 333/332 for the reference put the worst pair at -1.11 points, well within the -3.00 limit, with both test halves passing. **Recommendation:** You can confidently publish the "at least x14.2 with quality held" claim.