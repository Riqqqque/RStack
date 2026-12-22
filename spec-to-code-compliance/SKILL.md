---
name: spec-to-code-compliance
description: "Compare requirements, a design, issue or spec against implementation. Use for scope audits, missing requirements or parity with a written contract."
---

# Spec To Code Compliance

1. Freeze the user-approved source and revision. Extract atomic obligations with IDs, exceptions, scope and mandatory versus optional wording. Incorporate later corrections. Resolve conflicting versions or label the ambiguity. Without an authoritative source, narrow the review to stated behavior.

2. Reuse the task checklist. For each obligation trace the public entry point, actual dispatch and state change through the active build. Capture a file and symbol, decisive guard or branch, and a positive and negative observation. Search registrations, feature flags, generated code and alternate names before declaring an omission.

3. Classify each as met, partial, missing, contradicted or unverified. Record stronger or undocumented behavior separately. Challenge negative findings against alternate implementations. Count every requirement including unreadable or deferred ones. In implementation mode fix gaps and repeat affected checks. In review mode deliver the evidence and stop.

Use one shared requirements list and evidence set. Reuse verified results. Do not start overlapping reviews or expand the requested scope.
