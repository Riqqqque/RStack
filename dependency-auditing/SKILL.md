---
name: dependency-auditing
description: "Audit project dependencies for known advisories, compatibility, unnecessary packages, version drift or update risk."
---

# Dependency Auditing

1. Compare direct manifests with lockfiles and the resolved runtime and build graphs. Identify how each flagged transitive dependency enters the shipped artifact. Check target framework, peer constraints, platform and minimum supported versions.

2. Use read-only local inspection first. Verify current advisories and fixed version ranges with primary sources. Keep private manifests, registries and tokens local. Do not run untrusted package scripts or upload the dependency graph. Separate affected versions from confirmed reachable use.

3. Check dynamic loading, generated code and packaging before calling a package unused. Rank findings by exposure and impact. Suggest the smallest compatible fix. On authorized edits, inspect lockfile churn, run focused tests and build, then recheck resolution. Report unavailable checks.
