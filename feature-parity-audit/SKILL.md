---
name: feature-parity-audit
description: "Compare a replacement, port, redesign or rewrite to an earlier working version for lost features and behavioral differences."
---

# Feature Parity Audit

1. Establish the reference version, candidate and approved changes. Use a separate fixture or read-only artifact instead of resetting work. Inventory entry points, flags, shortcuts, file formats, defaults, persistence, migration, error handling and accessibility. Include uncommon operations such as undo, reconnect or restore.

2. Run equivalent inputs in isolated copies against both versions. Record expected side effects, state after restart, errors and timing when relevant. Use normalized comparisons for volatile IDs and timestamps. Preserve intentional improvements and identify unsafe legacy behavior rather than reproducing it.

3. Classify each behavior as equivalent, intentionally changed, missing, regressed or unverified. Separate launch parity from functional parity. In implementation mode repair in-scope regressions and replay the matrix. Never claim parity from screenshots alone.

Use one shared requirements list and evidence set. Reuse verified results. Do not start overlapping reviews or expand the requested scope.
