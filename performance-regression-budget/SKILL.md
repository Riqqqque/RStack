---
name: performance-regression-budget
description: "Define and evaluate measurable performance acceptance thresholds across builds, including frame times, memory, startup or latency."
---

# Performance Regression Budget

1. Find agreed thresholds, workload, machine, units and direction. If absent, establish a provisional baseline and label proposed limits. Never invent a release blocker or silently weaken an existing target.

2. Capture matching conditions and confirm equal work and quality with benchmark-checklist. Compare paired runs and tail behavior. For lower-is-better metrics compute candidate minus baseline. For higher-is-better reverse the difference. Divide by the positive baseline for percentage regression. For zero or invalid baselines use absolute deltas only.

3. For each metric state target, measured values, spread, sample count, margin and pass, fail or inconclusive. Separate strict absolute limits from noisy relative comparisons. Investigate regressions within scope. Never reset baselines just to make a run pass.
