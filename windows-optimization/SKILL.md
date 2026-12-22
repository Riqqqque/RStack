---
name: windows-optimization
description: "Diagnose or tune Windows performance, startup, drivers, services, network or device settings."
---

# Windows Optimization

1. Read any local notes about this PC first. Record the symptom, workload, affected device and live version. Use targeted read-only counters and event windows. Distinguish app bottlenecks from system settings. Respect resource, display and audio rules. Check for a running game once immediately before a resource-intensive local job and defer that job if it is running. Skip the check for lightweight diagnostics. Never poll.

2. Before any authorized change, capture the exact previous value including absence, scope, startup mode and relevant dependencies. Prepare recovery commands. Verify the target is visible to normal Windows outside Store package redirection. Preserve security, accessibility and working devices.

3. Make the smallest reversible change within permission. Repeat the same workload, check dependent devices, and report measured differences and the rollback location. Flag pending reboot or live verification. Do not restart or make unrelated changes.
