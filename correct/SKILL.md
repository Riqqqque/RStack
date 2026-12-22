---
name: correct
description: "Address recurring engineering mistakes when the user wants a durable correction."
---

# Correct

1. Separate the recurring error from the latest symptom. Find the example, default or missing check that encourages it. Identify the intended invariant and an example that should still be allowed.

2. Prefer a narrow test, type constraint or corrected example within authorized scope. Use instructions for judgment calls. Never silently change global policy, memory, automation or unrelated projects.

3. Verify the original mistake is caught and the legitimate example still works. Show what future runs will see and any remaining manual step.
