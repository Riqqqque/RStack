---
name: long-running-stability
description: "Investigate resource growth and degradation over repeated cycles. Run a bounded soak only when explicitly requested."
---

# Long Running Stability

1. Define duration, workload, sample interval, expected idle recovery and stop thresholds. Use an isolated process and disposable data. Estimate memory, disk and CPU before starting. Enforce process and aggregate limits, leave headroom and stop on gaming, distress or loss of monitoring. Never start indefinite jobs or scheduled work.

2. Measure idle baseline, warm-up and repeated identical cycles followed by quiet periods. Track private bytes, working set, handles, threads, queue length, dropped work and relevant latency. Keep bounded samples, aggregates and a small ring buffer. Do not force collection unless testing a specific hypothesis.

3. Compare post-idle floors and growth per operation across windows. Separate cache plateaus and transient allocation from sustained growth. Recheck output validity, shutdown and cleanup. State exact duration, completed cycles, peaks and early stop reasons. Never extrapolate a short smoke test to overnight reliability.
