---
name: blast-radius
description: "Trace what a proposed change could break across callers, saved data, versions or services."
---

# Blast Radius

1. Identify the changed contract and the assumption that would make it safe. Search direct consumers and indirect paths such as configuration defaults, reflection, serialized fields, queued work and old clients.

2. Pick the most fragile consumer outside the diff. Exercise the old input against the new path or simulate a mixed-version boundary with a disposable fixture. Check rollback after a partial write.

3. Give the caller, trigger, symptom and evidence. Distinguish observed failures from predicted risks. If no code is available, provide the concrete test that would settle the question.
