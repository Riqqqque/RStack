---
name: regression-prevention
description: "Plan or add regression coverage for recurring failures, risky changes, compatibility or edge cases."
---

# Regression Prevention

1. Turn a failure into an invariant visible at a public boundary. Identify the smallest input or state transition that violates it. Include a nearby valid case so an unconditional rejection cannot pass.

2. Select boundaries that can actually fail, such as old data, retries, cancellation, duplicate events, partial writes and restart recovery. Use deterministic clocks, seeds, isolated fixtures and bounded waits. For cheap reproducible bug fixes use the tdd workflow.

3. Show sensitivity using the prior failure or a safe negative control. Check neighboring behaviors, rerun the focused suite and build after edits. Document any integration-only risk. Avoid brittle snapshots and silent retries that mask flakes.
