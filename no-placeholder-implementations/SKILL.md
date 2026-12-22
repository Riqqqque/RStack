---
name: no-placeholder-implementations
description: "Check for unfinished stubs, fake successes, nonfunctional controls, ignored settings or demo data in a feature expected to work."
---

# No Placeholder Implementations

1. Map each promised user action to the actual handler and result in the active configuration. Use targeted searches for empty handlers, fabricated responses, unconditional success, unimplemented exceptions, disabled branches, ignored arguments and TODOs. Inspect usage before classifying. Leave intentional test doubles, samples and scoped prototypes alone.

2. Vary the input, force an expected failure through a fake dependency, and reopen when persistence matters. Check that the real path consumes the setting or return value. Identify a fallback that reports success without completing the operation.

3. For authorized implementation, replace the incomplete branch and add a behavioral check. If a dependency is absent, report the exact gap or provide an honest unavailable state within scope. Never remove a marker or hardcode a sample merely to pass.

Use one shared requirements list and evidence set. Reuse verified results. Do not start overlapping reviews or expand the requested scope.
