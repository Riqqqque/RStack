# Runtime selection

Prefer the project tool. Verify the fallback runtime and command help first. If the tool needs a newer runtime than the system has, use a project-local SDK folder. Verify dotnet.exe there and check --list-runtimes. In a short-lived PowerShell process set DOTNET_ROOT to that directory, DOTNET_PROCESSOR_COUNT to 2 and DOTNET_CLI_TELEMETRY_OPTOUT to 1. Respect the project SDK and global.json. Use a process-local PATH prefix only if child tools require the same SDK.

Do not change persistent environment variables. Bound memory, disk and duration, set BelowNormal priority and never overlap builds or heavy workloads. Do not run a live trace or mutation campaign just to check installation.
