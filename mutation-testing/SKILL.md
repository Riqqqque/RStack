---
name: mutation-testing
description: "Evaluate whether .NET tests detect subtle changes. Use for mutation testing or suspiciously weak assertions. Execute only on an explicit testing request."
---

# Mutation Testing

1. Select a small high-risk method and its covering test project. Establish a passing baseline. Use a disposable checkout with matching code and test inputs, no live integrations, uploads or production data. Check existing Stryker configuration and reporters first. Never introduce faults into the working source.

2. Prefer the project-pinned tool. The local fallback is $HOME/.agents/tooling/stryker/dotnet-stryker.exe. Verify the runtime using the [runtime note](references/runtime.md). From the isolated test folder select the referenced production project and a single source glob with --project, --mutate and --concurrency 1. Confirm options using --help. Use local reports, a time cap and machine limits. Avoid solution-wide runs by default.

3. Inspect surviving boundary, boolean, removal and return-value changes. Distinguish equivalent behavior, no coverage, timeouts and invalid mutations. Add behavior assertions when in scope. Show the original passes, the altered case fails, then rerun affected tests. Report the slice, exclusions and survivors without extrapolating to the entire project.
