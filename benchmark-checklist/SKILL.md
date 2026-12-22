---
name: benchmark-checklist
description: "Validate a benchmark, FPS comparison, speedup claim or measured regression before reporting results."
---

# Benchmark Checklist

1. Fix the unit, direction, denominator and acceptance threshold. Check what was actually executed using counters, checksums or outputs. Identify the limiter and any caps, caching, errors, omitted work or changed quality.

2. Match builds, settings, workload, warm-up, hardware and background load. Separate cold from steady state. Alternate paired runs where feasible. Keep individual samples and report spread. If noise rivals the gain, call it inconclusive.

3. Report raw baseline and candidate, absolute delta and relative change against baseline. Distinguish throughput gains from elapsed time saved. For games include frame-time tails if measured. Bound the conclusion to the tested scenario and name the smallest missing real-world check.
