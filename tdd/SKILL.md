---
name: tdd
description: "Fix a reproducible bug with a cheap local test, add a failing regression test or work test-first."
---

# TDD

1. Reproduce through the narrowest public behavior in the existing harness. Use fake clocks or deterministic inputs where possible. Verify the failure is the reported symptom and that the harness itself works.

2. Apply the smallest production fix. Run the same test unchanged, then nearby cases and the required build. Preserve the test through refactoring. Avoid asserting incidental implementation details.

3. If a reliable test needs a live service, expensive setup or unavailable hardware, use a bounded repro and explain the coverage gap. Never claim a failing baseline you did not observe.
