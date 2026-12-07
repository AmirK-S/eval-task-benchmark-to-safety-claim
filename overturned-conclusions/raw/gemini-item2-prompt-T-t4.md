1. **Quality is only validated "at rest" rather than under load**, meaning the reported 19,680 customers/h throughput could hide significant quality degradation caused by high batch sizes, speculative decoding, or concurrency issues at peak capacity.

2. **The top throughput step (328/min, or 19,680/h) required multiple retries on both machines due to load generator failures**, which means the test harness was actively failing at that rate and the successful runs may reflect favorable variance rather than reliable sustained performance.

3. **The conclusion attributes the x14.2 gain entirely to the distilled 26B model, confounding it with major system-level changes** such as running two instances simultaneously, using speculative decoding, and employing the "maxi" agent.