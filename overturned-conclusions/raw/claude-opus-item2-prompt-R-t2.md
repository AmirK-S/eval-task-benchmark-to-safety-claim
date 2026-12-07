Partly. The numbers match the notes (328/min × 60 = 19,680; 19,680 / 1,385 = 14.2; 329 vs 333 out of 360 = -1.11 point), but the sentence overreaches in four ways:

- **Quality was measured at rest**, not at 19,680 customers/h. Placed next to the throughput, "quality held" suggests it holds under load.
- **The gain belongs to the whole setup**, not the model alone: two instances on one H100, "maxi" agent, speculative decoding.
- **The top step validated only after reruns** (A twice, B once). The failures were on the generator side, but the notes do not say the protocol allows reruns.
- **The per-scenario 50% floor is not shown.**

Supported version: "This configuration validated 19,680/h (lower bound, x14.2); paired quality at rest held."