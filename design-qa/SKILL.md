---
name: design-qa
description: "Compare a rendered UI with an approved screenshot, mockup or design. Use for visual fidelity, layout and interaction acceptance."
---

# Design QA

1. Identify the authoritative reference, target viewport, scaling, theme, typography, content and state. Capture the equivalent real view using approved UI controls. Respect screen, audio, focus and privacy rules. When a reference is missing, label a usability review separately from a fidelity assessment.

2. Compare aligned views side by side at actual scale. Check hierarchy, baseline alignment, spacing, font wraps, color, contrast, clipping, icons and empty space. Inspect keyboard focus, hover, disabled, loading, long content, errors and resizing where applicable. Mask dynamic regions only with justification.

3. For each material gap give component, reproduction, expected versus observed result and severity. Fix common style causes first when authorized, then recapture the same state and check neighboring breakpoints. Do not update reference images to conceal defects. Keep private captures local.
