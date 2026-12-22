---
name: release-readiness
description: "Assess whether a build is ready to ship, audit packaging or verify an installed release."
---

# Release Readiness

1. Give a go or hold decision scoped to the target platform and artifact. Establish revision, local changes, version consistency, supported upgrade path and required gates. Use the documented build and focused regression tests.

2. Check package contents, architecture, hashes, signatures where required, configuration defaults and migration safety. Match the tested binary to the candidate. Where authorized, exercise clean startup, upgrade with disposable old data, core behavior and rollback. Protect existing settings and recordings.

3. Distinguish source, packaged, installed and public results. Identify each blocker, owner if known and smallest missing proof. Never infer permission to sign, publish, deploy, restart, push or replace an installation from a readiness request.
