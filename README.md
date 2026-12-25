# RStack

The 49 skills I use with Claude Code. Each folder holds a `SKILL.md` with short instructions for one kind of job: debugging, benchmarking, reviews, releases, Windows apps and Minecraft plugins.

They are written for how I work, mostly on a Windows PC, so expect some strong opinions. Read a skill before you use it and change what doesn't fit.

## Install

Copy the folders you want into your skills folder:

```powershell
git clone https://github.com/Riqqqque/RStack.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse RStack\systematic-debugging "$HOME\.claude\skills\"
```

A new chat picks them up. Some skills mention others by name, so copy those too if you want the full workflow.

## Extra setup

- `formal-verification` runs a pinned copy of the Z3 solver on Windows x64. From the cloned `RStack` folder:

  ```powershell
  python -m pip install --no-deps --only-binary :all: --require-hashes --target "$HOME\.claude\tools\formal-verification\z3-5.5.0.0" -r formal-verification\scripts\requirements-win-x64.txt
  ```

- `dotnet-trace-collect` and `mutation-testing` prefer your project's own `dotnet-trace` and Stryker. The fallback paths under `~/.agents/tooling` are where I keep mine.
- `minecraft-plugin-release-pass` and `windows-desktop-release-pass` run only when you type their name.

## The skills

| Skill | What it does |
|---|---|
| [anti-overengineering](anti-overengineering/SKILL.md) | Simplify a proposed design or diff when reviewing abstraction, complexity, duplicated logic or unnecessary dependencies. |
| [app-review-checklist](app-review-checklist/SKILL.md) | Apply Rique's 50-point checklist when planning, designing, building, changing, auditing, testing, or reviewing his apps, websites, APIs, and services. |
| [architect](architect/SKILL.md) | Design or refactor a feature crossing modules, ownership boundaries, protocols or storage. |
| [benchmark-checklist](benchmark-checklist/SKILL.md) | Validate a benchmark, FPS comparison, speedup claim or measured regression before reporting results. |
| [blast-radius](blast-radius/SKILL.md) | Trace what a proposed change could break across callers, saved data, versions or services. |
| [complete-all-tasks](complete-all-tasks/SKILL.md) | Execute a backlog, a long list, several deliverables, or a change across every target. |
| [correct](correct/SKILL.md) | Address recurring engineering mistakes when the user wants a durable correction. |
| [create-verification-skill](create-verification-skill/SKILL.md) | Create a reusable project-local skill to exercise real app, CLI or service behavior. |
| [dependency-auditing](dependency-auditing/SKILL.md) | Audit project dependencies for known advisories, compatibility, unnecessary packages, version drift or update risk. |
| [design-qa](design-qa/SKILL.md) | Compare a rendered UI with an approved screenshot, mockup or design. |
| [dotnet-trace-collect](dotnet-trace-collect/SKILL.md) | Investigate .NET pauses, CPU spikes, allocation pressure, hangs or GC issues. |
| [failure-injection](failure-injection/SKILL.md) | Test resilience to timeouts, unavailable storage, cancellation, malformed input, partial writes or races using bounded disposable fixtures. |
| [feature-parity-audit](feature-parity-audit/SKILL.md) | Compare a replacement, port, redesign or rewrite to an earlier working version for lost features and behavioral differences. |
| [formal-verification](formal-verification/SKILL.md) | Verify correctness when implementing or reviewing performance optimizations, including faster math, caches, batching, fewer allocations, parallel scheduling and lock changes. |
| [game-icon-art](game-icon-art/SKILL.md) | Draw and refine original SVG icons for game HUDs and shops, with a local renderer and actual-size comparisons. |
| [gh-fix-ci](gh-fix-ci/SKILL.md) | Investigate failing GitHub Actions jobs on a branch or pull request. |
| [how](how/SKILL.md) | Explain how an existing code path, feature or subsystem works in a repository. |
| [implementation-depth](implementation-depth/SKILL.md) | Implement or verify a feature end to end across relevant UI, service, storage, configuration and runtime boundaries. |
| [independent-final-review](independent-final-review/SKILL.md) | Independently check substantial completed work before handoff, especially cross-module changes or multi-item implementation. |
| [interactive-web-qa](interactive-web-qa/SKILL.md) | Exercise a website, localhost UI or browser-based workflow interactively after changes. |
| [interrogate](interrogate/SKILL.md) | Stress-test a design or code diff during adversarial review, PR review or a full project review. |
| [long-running-stability](long-running-stability/SKILL.md) | Investigate resource growth and degradation over repeated cycles. |
| [maintain-verification-skill](maintain-verification-skill/SKILL.md) | Update an existing project verification skill after UI, CLI, feature or test behavior changes. |
| [minecraft-engineering](minecraft-engineering/SKILL.md) | Build, fix or review Minecraft mods, plugins, addons, datapacks and server gameplay or tick performance. |
| [minecraft-plugin-release-pass](minecraft-plugin-release-pass/SKILL.md) | Use when a Minecraft plugin/mod change needs the full finish pass: version bump if needed, local build, docs/wiki sync, release asset checks, and publish verification on Windows. |
| [minecraft-plugin-skill](minecraft-plugin-skill/SKILL.md) | Design and review Minecraft plugin chest GUIs and player-facing formatting, and check that menu hints and commands do what they say. |
| [mutation-testing](mutation-testing/SKILL.md) | Evaluate whether .NET tests detect subtle changes. |
| [no-placeholder-implementations](no-placeholder-implementations/SKILL.md) | Check for unfinished stubs, fake successes, nonfunctional controls, ignored settings or demo data in a feature expected to work. |
| [performance-engineering](performance-engineering/SKILL.md) | Optimize runtime, memory, frame times, latency or throughput, including algorithmic and mathematical improvements. |
| [performance-regression-budget](performance-regression-budget/SKILL.md) | Define and evaluate measurable performance acceptance thresholds across builds, including frame times, memory, startup or latency. |
| [prototype](prototype/SKILL.md) | Build a disposable proof of concept to answer a design, UI, state-machine or feasibility question before production changes. |
| [recall](recall/SKILL.md) | Resume project work or reconstruct where a specific project left off from local notes and live state. |
| [reflect](reflect/SKILL.md) | Extract a reusable procedure or lessons learned after a task or retrospective. |
| [regression-prevention](regression-prevention/SKILL.md) | Plan or add regression coverage for recurring failures, risky changes, compatibility or edge cases. |
| [release-readiness](release-readiness/SKILL.md) | Assess whether a build is ready to ship, audit packaging or verify an installed release. |
| [sharpen](sharpen/SKILL.md) | Refine a vague prompt, engineering brief or task specification when asked to improve it. |
| [show-me-your-work](show-me-your-work/SKILL.md) | Provide an auditable engineering decision record, evidence trail or verification report. |
| [skill-evaluation](skill-evaluation/SKILL.md) | Evaluate skill triggering, overlap, regressions or improvement in Claude Code. |
| [spec-to-code-compliance](spec-to-code-compliance/SKILL.md) | Compare requirements, a design, issue or spec against implementation. |
| [systematic-debugging](systematic-debugging/SKILL.md) | Diagnose a bug, failing test, crash, intermittent regression or failed fix before changing production code. |
| [task-continuity](task-continuity/SKILL.md) | Keep unfinished work on track when a user adds a request mid-task, changes constraints, asks a side question, or resumes a multi-part task after interruption. |
| [tdd](tdd/SKILL.md) | Fix a reproducible bug with a cheap local test, add a failing regression test or work test-first. |
| [technical-writing](technical-writing/SKILL.md) | Write developer documentation, README instructions, API guides, changelogs or troubleshooting steps. |
| [unslop](unslop/SKILL.md) | Rewrite stiff, generic or AI-sounding prose in a natural, direct voice. |
| [verify-before-claiming](verify-before-claiming/SKILL.md) | Use when implementing multi-part features, improving visual or experiential quality, finishing work promised earlier, or reporting what is done, fixed, realistic, installed or ready. |
| [why](why/SKILL.md) | Investigate historical rationale for a code decision using commits, PRs and project records. |
| [winapp-ui-automation](winapp-ui-automation/SKILL.md) | Exercise running Windows desktop applications, especially WPF, WinUI and WinForms dialogs, settings, keyboard flows and restart persistence. |
| [windows-desktop-release-pass](windows-desktop-release-pass/SKILL.md) | Use when a Windows desktop app needs the full finish pass: real packaging, Git/GitHub setup if needed, release assets, and verification that the shipped app is the one users can actually run. |
| [windows-optimization](windows-optimization/SKILL.md) | Diagnose or tune Windows performance, startup, drivers, services, network or device settings. |

## Credits and license

RStack is under the [MIT license](LICENSE).

These 16 are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT). That license is in each folder and still applies:

`architect`, `benchmark-checklist`, `blast-radius`, `correct`, `create-verification-skill`, `how`, `interrogate`, `maintain-verification-skill`, `recall`, `reflect`, `sharpen`, `show-me-your-work`, `tdd`, `technical-writing`, `unslop`, `why`

Some of the others cover the same ground as skills from [Trail of Bits](https://github.com/trailofbits/skills), [Superpowers](https://github.com/obra/superpowers), [dotnet/skills](https://github.com/dotnet/skills), [mattpocock/skills](https://github.com/mattpocock/skills), [WinApp CLI](https://github.com/microsoft/winappCli) and [OpenAI](https://github.com/openai/skills). The text here is not copied from them, but they are worth a look.
