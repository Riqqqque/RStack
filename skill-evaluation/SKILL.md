---
name: skill-evaluation
description: "Evaluate skill triggering, overlap, regressions or improvement in Claude Code. Perform repeated model comparisons only on explicit request."
---

# Skill Evaluation

1. Define the promised behavior and non-goals. Build synthetic prompts covering direct and paraphrased requests, a near miss, an unrelated control, a conflict, and one realistic failure. Reserve unseen cases. Do not mine chat histories or send personal data.

2. Separate structural validation, user/project discovery, actual selection and correct outcomes. Check SKILL.md metadata, invocation settings in the frontmatter (disable-model-invocation, user-invocable) and resource paths. A listing alone proves only availability. Inspect selected skill reads and final artifacts in isolated fresh sessions. Do not name the skill in implicit tests.

3. For an approved comparison match model, effort, fixtures and tools across baseline and candidate. Isolate configuration without copying authentication files. Limit trials and budget. Score missed and spurious triggers, required outcomes, safety, time and measured usage. Fix the narrow cause, rerun failures and controls. Disclose sample size and uncontrolled variation.
