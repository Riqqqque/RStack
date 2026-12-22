---
name: dotnet-trace-collect
description: "Investigate .NET pauses, CPU spikes, allocation pressure, hangs or GC issues. Capture live diagnostics only when requested and safe."
---

# .NET Trace Collection

1. Define a repeatable symptom and timing marker. Confirm exact PID, version, runtime, permissions and diagnostic support. Prefer existing small artifacts. Never collect unrelated processes, production dumps or private content by default. For unsupported runtimes explain the gap.

2. Use the project tool or $HOME/.agents/tooling/trace/dotnet-trace.exe with the [runtime note](references/runtime.md). Check list-profiles. Start with dotnet-common for runtime events, dotnet-sampled-thread-time for stack samples, or a short targeted GC profile when warranted. Example arguments: collect -p <PID> --profile dotnet-common --duration 00:00:00:15 --buffersize 32 -o <new-private-path.nettrace>. Monitor file size and process memory separately. Stop on overhead, game launch or quota.

3. Check file integrity, dropped events and coverage of the actual symptom. Compare with an equivalent quiet interval. Sampled thread time includes waits. Corroborate CPU with counters, GC with allocation and pause data, hangs with thread state. Keep sensitive traces local and clean temporary artifacts.
