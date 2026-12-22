---
name: anti-overengineering
description: "Simplify a proposed design or diff when reviewing abstraction, complexity, duplicated logic or unnecessary dependencies."
---

# Anti Overengineering

1. Identify the current requirement, real callers, supported variants and invariants. For each new layer, package or option ask what actual problem it solves and what would fail without it. Check runtime bindings, compatibility, tests and extension points before labeling something unused.

2. Compare a direct implementation with the proposed design on error handling, ownership, change cost, readability and measurable performance. Preserve boundaries that protect security, testability, concurrency and public contracts. Avoid abstractions that only anticipate unrelated future work.

3. If authorized, simplify locally in reversible steps. Verify identical externally required behavior, relevant tests and build. Explain the concrete maintenance benefit and remaining tradeoff. Avoid unrelated rewrites, deletion for line count or unsupported performance claims.

Use one shared requirements list and evidence set. Reuse verified results. Do not start overlapping reviews or expand the requested scope.
