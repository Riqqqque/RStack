---
name: failure-injection
description: "Test resilience to timeouts, unavailable storage, cancellation, malformed input, partial writes or races using bounded disposable fixtures."
---

# Failure Injection

1. Define the invariant, failure boundary and recovery condition first. Use synthetic data, in-memory fakes, test directories and deterministic clocks. Never fill a real disk, disable networking, interfere with live services or games, corrupt a save, or terminate unrelated processes.

2. Establish a healthy control. Inject one fault immediately before, during or after the relevant transition through a test seam. Check error visibility, retry limits, cancellation, idempotency and cleanup. Exercise duplicates and out-of-order completion when a retry can overlap the original.

3. Remove the fault and repeat the original action. Verify data, queue depth, handles, pending reservations and absence of duplicate effects. Record seed, trigger and expected versus observed result. Distinguish simulation coverage from verified real-world recovery.
