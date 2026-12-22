---
name: minecraft-engineering
description: "Build, fix or review Minecraft mods, plugins, addons, datapacks and server gameplay or tick performance."
---

# Minecraft Engineering

1. Read project notes. Determine the exact game, loader or server platform, mappings, JDK, API and dependencies from manifests, wrapper, build files and resolved versions. Verify uncertain behavior against matching official docs and versioned examples. Resolve conflicts before coding.

2. Follow the platform's thread and region ownership rules. Check tick cost with realistic entity and player counts, event cancellation, lifecycle cleanup, permissions, save compatibility and reconnects. For packs verify format, namespaces, resource paths and client compatibility.

3. Use the project's Gradle wrapper where present with limited workers and the documented tasks. Inspect packaged metadata and resources. Distinguish build success from real server, multiplayer and client results. Require current authorization for deployment and restarts.
