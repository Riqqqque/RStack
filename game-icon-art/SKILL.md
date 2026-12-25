---
name: game-icon-art
description: Draw and refine original SVG icons for game HUDs, shops, inventories, and item cards. Use when creating or restyling game icons that must match a reference style and stay readable at their actual UI sizes.
---

# Game icon art

Deliver editable SVGs and transparent PNGs. Use an existing approved icon set as the style reference when available. Open two or three representative assets before drawing, including the closest match for the new subject or rarity. Record the actual display sizes and background. If the game provides no sizes yet, preview at 48 and 103 px as a starting point.

1. **Draw for the smallest slot first.** Sketch two different silhouettes if the subject is new or ambiguous. Pick the one that reads fastest when reduced. Give each icon one focal feature and leave enough negative space around details that identify it. Put detail into the silhouette, large color blocks, and shading planes before adding small accents.
2. **Match what makes the existing art recognizable.** Compare outline weight, angle, how much of the square the subject fills, light direction, and where the brightest colors land. Use hard lit and shaded faces for dimension. For the chunky sample style on a 256-unit canvas, start around 216–230 units of subject extent, 10–14 for exterior outlines, 6–9 for important interior seams, and 10 or more for critical gaps. Adapt those numbers to the project's own references.
3. **Render and look at it.** Use the bundled [renderer](scripts/render_icons.py) or the project's existing SVG pipeline. View the proposed icon beside approved icons on the actual UI background at the smallest and a typical display size. Look for a lost silhouette, dark-on-dark forms, competing highlights, details that merge, or effects that distract from the subject. A successful export proves the file renders. It does not prove the drawing works.
4. **Revise the drawing and compare again.** Fix the most visible issue first. If somebody already owns art direction for the game, show them the actual size comparison and ask for concrete changes. Otherwise, use a separate review pass against the same reference images. Inspect the updated preview before exporting. If one SVG cannot retain the right details at both sizes, make a simplified small variant.
5. **Hand off usable files.** Export the project's required sizes, confirm alpha and padding, and show the final artwork at real display sizes. Say what was visually checked and whether it was checked in the game. If you cannot view rendered images, provide the preview and leave visual acceptance open.

See the [README](README.md) for setup and a worked example, or the [art direction notes](references/art-direction.md) for how the sample icons were improved. No Figma account, MCP server, or image generation service is required.
