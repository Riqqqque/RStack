---
name: minecraft-plugin-release-pass
description: "Use when a Minecraft plugin/mod change needs the full finish pass: version bump if needed, local build, docs/wiki sync, release asset checks, and publish verification on Windows."
argument-hint: "[project-path] [version-or-tag]"
disable-model-invocation: true
---

# Minecraft Plugin Release Pass

## When to use

Use this when:
1. A Minecraft plugin or mod change is done and the user expects the project to be built before finishing.
2. The task includes a version bump, release tag, GitHub release, stable jar asset, or wiki/docs sync.
3. You are working in a Windows checkout and need a repeatable finish pass without forgetting verification.

Do not use this when:
1. The user only asked for exploration or diagnosis and does not want edits yet.
2. The repo is not a Minecraft plugin/mod project.
3. Release/publish access is unavailable and the task is only local code work.

## Inputs / context to gather

1. Confirm the real working repo path. If the user named a drive or folder, use that exact path.
2. Detect the build tool from repo files:
   - `pom.xml` -> Maven
   - `build.gradle`, `build.gradle.kts`, or `gradlew.bat` -> Gradle
3. Find the current version in the build file and `plugin.yml`/mod metadata.
4. Search for docs/wiki/jar-name references that need the same version change.
5. Check whether the repo uses:
   - a separate wiki checkout
   - a stable jar asset name in addition to a versioned asset
   - GitHub CLI (`gh`) for release operations

## Procedure

1. Build a small release checklist from the repo itself.
   - Version source files
   - Jar output path/name
   - README/docs/wiki files mentioning the old version
   - Release/tag naming convention

2. Apply the code fix first, then update release metadata in the same pass.
   - If the change is release-worthy, bump the project version before packaging.
   - Update `plugin.yml` or equivalent packaged metadata.
   - Update docs/wiki/download references that mention versioned jar names.

3. Follow project-specific build and resource instructions first. If the project says not to build or test locally, use its approved build machine and an isolated test server, and never use live servers.
   - Otherwise run the local build with the repo-native tool.
   - Maven: `mvn clean package`
   - Gradle: `.\gradlew.bat clean build --warning-mode all`
   - If the task is a targeted fix, also run the narrowest relevant test command before or after the full build.

4. Inspect the produced artifact.
   - Confirm the expected jar exists in `target\` or `build\libs\`.
   - If relevant, inspect packaged metadata to confirm the version inside the jar matches the intended release.
   - If the workflow depends on a stable asset name, make sure both the versioned jar and stable jar are present or can be attached.
   - If Hangar direct upload is part of the finish pass, check the jar size early and confirm the packaging strategy still supports direct upload instead of assuming an external download URL is acceptable.

5. Sync docs and wiki before publish.
   - Update repo docs and wiki docs together when they both mention the artifact/version.
   - If the wiki is a separate git checkout, commit and push it separately from the main repo.
   - If a temp wiki folder looks stale or is no longer a git repo, clone a fresh wiki checkout before editing or validating it.

6. Run a final hygiene pass.
   - `git diff --check`
   - Review build warnings for anything that is actually blocking.
   - On Windows, CRLF/LF warnings alone are usually noise unless they create a failing check or broken artifact.

7. Publish and verify only the external actions actually authorized; permission to publish artifacts does not itself authorize Git pushes, tags, wiki changes, or deployment.
   - Push the code repo first.
   - Create or update the release tag only after the push if the tag does not exist yet.
   - Use supported `gh` JSON fields when verifying release state.
   - If `gh run watch` is too slow or times out, switch to `gh run view --json status,conclusion,jobs` instead of waiting blindly.
   - For Hangar uploads, verify the public project/version pages and the actual jar download endpoint, not just the API response.
   - Confirm the release page, asset names, and latest download URL if the repo uses one.
   - For Modrinth API uploads from Windows, prefer explicit-timeout HTTP calls if shell-based PATCH/POST commands start hanging.

## Efficiency plan

1. Search for version strings and jar-name references once, then patch them in one coordinated pass.
2. Detect build tool from root files instead of probing commands blindly.
3. Prefer the narrowest relevant regression test plus one final full package/build.
4. Cache the exact release command and successful asset names from prior runs if this repo already has a stable pattern.
5. Stop digging into line-ending warnings unless `git diff --check` or the build actually fails.

## Pitfalls and fixes

- Symptom: wrong checkout gets built or released.
  - Likely cause: an old copy still exists somewhere else.
  - Fix: confirm the canonical repo path before editing or publishing.

- Symptom: release verification says "release not found".
  - Likely cause: the tag was queried before creation.
  - Fix: push first, then create the tag/release, then verify it.

- Symptom: release has the right code but stale docs/wiki or stale jar references.
  - Likely cause: version bump was treated as code-only.
  - Fix: update code version, docs/wiki references, and assets together.

- Symptom: wiki validation or edits fail unexpectedly.
  - Likely cause: the temp wiki folder is stale or no longer a valid git checkout.
  - Fix: clone a fresh wiki copy before editing, validating, committing, or pushing.

- Symptom: GitHub Actions verification stalls even though the workflow likely continued.
  - Likely cause: `gh run watch` timed out locally.
  - Fix: query the run directly with `gh run view --json status,conclusion,jobs`.

- Symptom: Hangar direct upload keeps failing or forces an external URL.
  - Likely cause: the jar is too large because heavy libraries were shaded into it.
  - Fix: re-check the packaging strategy, keep the artifact small enough for direct upload, and prefer platform/runtime library loading when the plugin ecosystem supports it.

- Symptom: Hangar upload returns `404` even though the project exists.
  - Likely cause: the API key is authenticated but missing `create_version` or other required scopes.
  - Fix: inspect the token's effective permissions/JWT claims and mint a properly scoped release key before changing multipart payloads blindly.

- Symptom: inventory/build/test fix is complete but the final answer is missing proof.
  - Likely cause: build and artifact checks were skipped late in the pass.
  - Fix: always finish with a concrete local build/test command and note the artifact/version outcome.

- Symptom: Modrinth upload hangs before returning a response.
  - Likely cause: long-lived shell HTTP invocations can be unreliable on Windows.
  - Fix: retry with an explicit-timeout HTTP client and keep the multipart `data` JSON well-formed.

- Symptom: Paper server boot test hangs during manual validation.
  - Likely cause: stop input was piped incorrectly.
  - Fix: on Windows PowerShell, use `Write-Output 'stop' | java ...` for a clean non-interactive shutdown.

## Verification checklist

1. The repo builds successfully with its native tool in the project-authorized environment.
2. Any targeted regression tests for the changed area pass.
3. The produced jar exists at the expected path and carries the intended version metadata when inspected.
4. Docs/wiki references match the shipped version and asset names.
5. `git diff --check` is clean, or any remaining warnings are understood and non-blocking.
6. If publishing was in scope, the release tag, asset list, and latest-download path all resolve as expected.
7. If Hangar publishing was in scope, the upload is verified from the public version page and jar download endpoint, and the API key scopes were sufficient for the actual publish path.
