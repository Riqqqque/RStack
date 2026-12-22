---
name: implementation-depth
description: "Implement or verify a feature end to end across relevant UI, service, storage, configuration and runtime boundaries."
---

# Implementation Depth

1. Start at the real user or API entry point. Follow one representative interaction through event wiring, validation, state ownership, business logic, persistence, error reporting and the final observable result. Mark only relevant layers. Avoid adding infrastructure to satisfy a checklist.

2. Vary the input and check the downstream operation actually changes. Exercise cancellation or failure, stale state, retry and restart as applicable. Check production registration, flags, packaging and active installation. A stored option that no active component reads is incomplete.

3. Record decisive evidence at each necessary boundary in the shared checklist. For requested implementation close missing links and rerun the full path. Keep separate the results from mocked tests, integrated runs and the actual installed product. Explain any unavailable stage precisely.

Use one shared requirements list and evidence set. Reuse verified results. Do not start overlapping reviews or expand the requested scope.
