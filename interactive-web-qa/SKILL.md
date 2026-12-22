---
name: interactive-web-qa
description: "Exercise a website, localhost UI or browser-based workflow interactively after changes. Use for functional browser QA across routes, forms and responsive layouts."
---

# Interactive Web QA

1. Define the acceptance flow, test account or disposable data, primary viewport and a narrow viewport. Use the existing approved browser skill and available browser interface. Use the project Playwright suite for automated regression tests where configured. Do not change sandbox settings or install a new browser to satisfy a workflow.

2. Establish a baseline. Exercise the actual user journey with semantic controls, refresh observations after navigation, and verify the resulting page state. Check keyboard flow, focus, scrolling, validation, empty or failed states, reload persistence and duplicate submission where relevant. Keep real purchases, sends, uploads and external mutations out of tests without authorization.

3. Record exact route, viewport, observed symptom and reproduction. Recheck after fixes and restore temporary viewport changes. Use design-qa when a visual target exists. Distinguish passing automated tests from the browser states directly observed. Never claim device coverage from resizing alone.
