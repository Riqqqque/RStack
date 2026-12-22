---
name: interrogate
description: "Stress-test a design or code diff during adversarial review, PR review or a full project review."
---

# Interrogate

1. Define the scope from the request and verify base, working tree and relevant untracked files. For a design, state the contract under review.

2. For broad reviews, divide independent risk areas among available reviewers when the session permits. Keep a focused review local. The lead verifies findings and removes duplicates. Challenge the happy path from separate perspectives including compatibility, error recovery, concurrency, accessibility and resource use where relevant. Try to disprove each concern with an existing guard, counterexample or focused local test.

3. Lead with reproducible findings ordered by impact, with location, trigger, observed outcome and smallest fix. Separate untested risks and coverage gaps. Keep review-only requests read-only. Follow the user's broader review checklist.
