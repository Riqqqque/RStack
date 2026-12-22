---
name: systematic-debugging
description: "Diagnose a bug, failing test, crash, intermittent regression or failed fix before changing production code."
---

# Systematic Debugging

1. Collect the precise failure, build, inputs, first bad transition and smallest safe reproduction. Compare a working case on the same environment. For intermittent issues track attempts, frequency, timing and correlated state. Protect user data.

2. Trace incorrect data backward across boundaries. At each boundary check what was sent and received. Rank explanations by evidence. Choose a single discriminating experiment and predict which result would refute the leading explanation. Avoid bundling changes or adding sleeps to hide races.

3. If a hypothesis fails, keep the observation and discard the unsupported premise. Repeated failed fixes call for reassessing ownership, lifecycle and the repro itself. Once isolated, use a failing regression check when practical, repair the cause and run the original path plus adjacent cases. Separate verified cause from plausible hypotheses.
