---
name: windows-desktop-release-pass
description: "Use when a Windows desktop app needs the full finish pass: real packaging, Git/GitHub setup if needed, release assets, and verification that the shipped app is the one users can actually run."
argument-hint: "[project-path] [version-or-tag]"
disable-model-invocation: true
---

# Windows Desktop Release Pass

## When to use

Use this when:
1. A Windows desktop app is expected to ship as a real installable or portable app, not just source code.
2. The task includes packaging, Git/GitHub setup, release assets, version tags, or release automation.
3. The user expects the agent to handle the repo and release work end to end.

Do not use this when:
1. The user only asked for architecture discussion or investigation with no edits.
2. The project is not a Windows desktop app.
3. Publish/release access is unavailable and the task is only local code work.

## Inputs / context to gather

1. Confirm the exact repo path the user named.
2. Detect the app stack and packaging flow from repo files.
   - Python desktop app: `pyproject.toml`, `requirements*.txt`, `build.ps1`, `*.spec`, `installer/`
   - Tauri: `src-tauri/`, `tauri.conf.json`, `package.json`, Rust/Cargo files
   - Other Windows app stacks: identify the native build/package entrypoints before guessing commands
3. Find the version source of truth and where release asset names are derived.
4. Check whether the workspace already has `.git` and whether `gh` is part of the repo flow.
5. Search docs for release instructions, asset names, installer expectations, and update/install notes.
6. The agent's shell may run inside a Store (MSIX) package. Determine whether installer checks run from a native unredirected process; MSIX/AppData redirection can make a package identity or version check point at a private cache rather than the physical installed app.

## Procedure

1. Confirm the deliverable shape before editing.
   - Is this supposed to be an installable app, a portable zip, or both?
   - Does the user expect no console window, default-app friendliness, or other Windows polish?
   - If the user said the app is "not a toy script" or similar, treat packaging/docs/tests as part of the core deliverable.

2. Build the app's real finish checklist from the repo.
   - Version file(s)
   - Build script(s)
   - Installer/portable output paths
   - Docs or checklists that mention release steps
   - GitHub Actions workflows and release triggers

3. Apply the feature/fix first, then do packaging-aware verification.
   - Run the narrowest relevant tests for the changed area.
   - Run the repo-native package/build command.
   - Prefer the local development build path first if the release path depends on machine-specific tooling.

4. Verify the actual runnable app, not just source success.
   - Confirm the expected EXE/installer/zip exists.
   - Use the app's best smoke path:
     - Python/Qt example: source launch plus packaged EXE launch, with `QT_QPA_PLATFORM=offscreen` only as partial validation.
     - Tauri/native example: smoke the built or installed desktop app, not a browser-only preview.
   - Check for visible console windows or leftover helper processes if the app is supposed to be a clean GUI app.
   - After meaningful changes or version bumps, treat the installed local copy as part of the finish pass: install or update the exact qualified signed release on the local PC and confirm the installed executable version/launch behavior instead of stopping at repo build artifacts.
   - For installers/startup registration, verify the physical executable path, native shortcut and uninstall registration, startup-task execution, loaded settings, preserved user data, and responsive host/worker from an unredirected Windows process. Do not use a private package-cache path as a startup target.
   - If the app owns file associations or default-app registration, verify the installer/update path refreshed the app-facing registration state. Do not claim Windows `UserChoice` defaults were silently forced unless that was explicitly verified.

5. Handle repo setup if the workspace is not initialized.
   - If `.git` is missing and Git/GitHub work is in scope, treat it as initialization work.
   - Use `git init -b main` for an empty repo when appropriate.
   - Create/push the GitHub repo with `gh` if that is part of the requested outcome.
   - Do not blindly copy a machine-global Git email into repo-local identity without user approval.

6. Make release automation match the user's install expectations.
   - Prefer tag-driven release workflows over manual uploads when the user wants every update published.
   - Publish the same exact qualified signed installer/package that was installed locally, plus checksums when the repo pattern supports them; do not substitute an unsigned development package.
   - If local installer tooling is optional, keep a local dev path and a stricter CI release path separate.

7. Finish with docs/release hygiene.
   - Update README/release checklist/update docs if the workflow changed.
   - Run `git diff --check`.
   - Verify the final asset names, tag name, and release URL if publish work was included.

## Efficiency plan

1. Detect stack/build tooling from repo files before trying commands.
2. Search version strings, asset names, and workflow triggers once, then patch them in one coordinated pass.
3. Separate local dev packaging from release CI packaging when installer tooling is missing locally.
4. Reuse known-good verification paths:
   - published release asset as canonical installer source when local install/update is part of the task
   - packaged EXE launch for desktop smoke
   - release asset list plus checksum verification for publish work
5. Stop exploring once the runnable artifact, docs, and release state all line up.

## Pitfalls and fixes

- Symptom: the build passes but the shipped Windows app still is not trustworthy.
  - Likely cause: only source/tests were checked.
  - Fix: verify the packaged EXE or installed app directly, and prefer the installed local copy when the workflow is supposed to ship an installer/update path.

- Symptom: a locally installed build and public release diverge, or an unsigned development package is about to ship.
  - Likely cause: packaging, installation, and publication used different artifacts or a required qualification gate was skipped.
  - Fix: identify the exact signed artifact after all required validation/signing gates pass; install that artifact locally first, then publish its installer/package and checksum. Do not bypass a gate without the user's explicit documented waiver.

- Symptom: an installer/version check succeeds in the agent's shell but the native startup task fails (for example `0x80070002`).
  - Likely cause: MSIX/AppData redirection resolved paths into a private package cache instead of the real Windows installation.
  - Fix: repeat verification from an unredirected process and check physical path resolution, native registration, startup execution, settings/data preservation, and host/worker responsiveness. Accept Windows-normalized scheduled-task XML defaults/SID-to-account conversion, but reject disabled, elevated, wrong-user, or unresolved tasks.

- Symptom: a GitHub-ready app still requires manual upload every release.
  - Likely cause: packaging was done, but release automation was not added.
  - Fix: add a tag-driven workflow that publishes the actual Windows assets the user expects.

- Symptom: local packaging fails on a machine without installer tooling.
  - Likely cause: installer creation was treated as mandatory for every build.
  - Fix: keep a local portable/dev path and reserve installer-required builds for release CI when appropriate.

- Symptom: a new workspace looks broken because `git status` is not meaningful.
  - Likely cause: there is no `.git` directory yet.
  - Fix: switch from dirty-tree assumptions to repo-initialization steps.

- Symptom: a GUI app still shows a cmd window or leaves helper processes running.
  - Likely cause: the finish pass stopped at packaging.
  - Fix: include a real launch/close smoke that checks GUI polish and cleanup behavior.

## Verification checklist

1. The repo builds with its native packaging/build path.
2. Targeted tests or smoke checks for the changed area pass.
3. The expected runnable Windows asset exists at the expected path.
4. The packaged or installed app launches through the real desktop path, not just a source/browser surrogate.
5. After a meaningful change or version bump, the installed local copy was updated and its executable/version behavior matches the intended release.
6. Native installer/startup verification was performed outside redirected AppData context and confirms physical paths, registration, startup execution, user-data preservation, and app/worker health when those features apply.
7. If file associations/default-app behavior is part of the product, installer-side registration was refreshed and any remaining Windows `UserChoice` confirmation requirement is stated honestly.
8. `git diff --check` is clean, or remaining warnings are understood and non-blocking.
9. If Git/GitHub work was in scope, the repo is initialized/pushed correctly and release metadata is intentional.
10. If release work was in scope, the tag/workflow/assets/checksums line up with the published release outcome; verify signed-out download, hash/signature, feed metadata, and update availability where the product provides them.
