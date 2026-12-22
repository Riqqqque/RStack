---
name: performance-engineering
description: "Optimize runtime, memory, frame times, latency or throughput, including algorithmic and mathematical improvements."
---

# Performance Engineering

1. Define the user-visible metric and correctness constraint. Reproduce a representative workload. Locate the bottleneck with bounded traces, allocation counts, timing or counters. Separate CPU, GPU, I/O, queues, contention and deliberate waits. Estimate the upper bound from the fraction of total time affected.

2. Analyze input scaling, redundant work, data movement, locality and synchronization before micro-optimizing. Compare candidate complexity and memory at realistic sizes. For mathematical shortcuts verify domain, overflow, precision, boundary cases, and worst-case error against a simple reference.

3. Change one factor at a time. Check output equivalence, quality and resource tradeoffs. Use benchmark-checklist for measured comparisons. Report user-visible gains separately from isolated timings. Avoid unbounded searches and respect machine and game limits.
