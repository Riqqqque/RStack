---
name: maintain-verification-skill
description: "Update an existing project verification skill after UI, CLI, feature or test behavior changes."
---

# Maintain Verification Skill

1. Compare the current feature map with changed entry points, flags, selectors and supported versions. Classify each affected behavior as added, changed, removed or still covered. Verify removals against supported releases.

2. Patch only stale procedures and missing observables in the requested local skill. Preserve unrelated custom checks. Prefer stable controls over coordinates and bounded readiness checks over sleeps.

3. Run a changed path, a negative control and an unchanged neighbor where safe. Check cleanup and skill discovery. State verified coverage and remaining gaps. Never schedule ongoing maintenance by default.
