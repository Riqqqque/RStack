---
name: winapp-ui-automation
description: "Exercise running Windows desktop applications, especially WPF, WinUI and WinForms dialogs, settings, keyboard flows and restart persistence."
---

# Windows UI Automation

1. Select the exact binary, version, PID and owned window. Prefer an isolated profile with disposable input. Use the available computer-use skill and its supported interface. Do not install another driver, attach to unrelated windows, or interact while a game or user holds focus. Respect display and audio limits.

2. Read current accessibility state, prefer stable automation IDs or role and name, and refresh after navigation. Scope modal controls to their own window. Use a bounded readiness check and stop on unexpected account, overwrite or permission dialogs. Use an inspected screenshot only if semantic targeting fails.

3. Verify the user-visible postcondition separately from the click. For persistence check save, close, reopen and cancel in the test profile. Include a keyboard-only and invalid-input path if pertinent. Restore test state, close only owned windows, redact captures and label any unavailable UI path.
