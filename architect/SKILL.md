---
name: architect
description: "Design or refactor a feature crossing modules, ownership boundaries, protocols or storage."
---

# Architect

1. Trace one real request through every boundary. Locate who owns state, who can mutate it and where cancellation, retries or partial failures land. Record the compatibility and resource constraints.

2. Compare two concrete designs with the same example, including an incremental option. Show the key signatures or data shapes. Count duplicated state, required caller changes and failure paths.

3. Prefer one authority per invariant and the smallest reversible migration. Specify rollout order, backward compatibility, rollback and the first end-to-end test. Respect design-only scope.
