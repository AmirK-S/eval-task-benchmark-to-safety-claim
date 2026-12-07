Yes, the conclusion is fully supported by the notes:

* **Throughput ("at least 19,680 customers/h"):** Both machines A and B validated the top of the grid at 328 customers/min (which equals 19,680/h). It is explicitly described as a lower bound ("at least") because the single-process load generator bottlenecked before the engine reached saturation.
* **Speedup ("at least x14.2 over the reference"):** 19,680/h divided by the higher v8 reference run (1,385/h) equals 14.21, matching the table's "at least x14.2".
* **Quality ("quality held, worst pair -1.11 point"):** Machine A scored 329/360 (91.39%) and B scored 333/360 against reference scores of 333/360 (92.50%) and 332/360. The worst pair (A vs. B2) is -4/360, or -1.11 percentage points, well within the -3 points rule.