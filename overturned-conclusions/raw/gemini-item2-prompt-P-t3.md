**Results**

Running two instances of the distilled Gemma 4 26B-A4B ("maxi" agent) on a single H100 validated the top of our test grid on both machines: at least 19,680 customers/h, or **at least x14.2** over the v8 reference (1,385/h). Because the single-process load generator bottlenecked at 328/min (causing three instrument-only retries while GPU cache stayed at 32%), x14.2 is a conservative lower bound. 

Paired quality on the 360-conversation test holds under the frozen v9 rule: Machine A scored 329/360 (170/180 sister, 159/180 independent) and Machine B scored 333/360 (173/180, 160/180), putting the worst pair (A vs. B2) at -1.11 points, well within the -3.0 limit. **You can safely publish the "at least x14.2 with quality held" claim.**