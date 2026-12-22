---
name: create-verification-skill
description: "Create a reusable project-local skill to exercise real app, CLI or service behavior."
---

# Create Verification Skill

1. Read project instructions, launch targets, test fixtures and existing controls. Locate the actual executable and a safe observable outcome. Prefer an existing test interface. Use disposable data, muted output and no real sends.

2. Create .claude/skills/verify-<app>/SKILL.md only in the requested project. Give it an app-specific trigger. Keep new local tool files out of version control using the repo's local exclusions. Record prerequisites, bounded launch and teardown, timeouts and safe stop conditions.

3. Map each covered feature to an action, external observable and failure signal. Include a negative control. Validate discovery and exercise one complete safe path. Preserve existing processes and user data. Mark hardware, sign-in or permission gaps explicitly.
