# Game icon art

Draw original game icons as SVG, then compare actual-size renders before shipping. The workflow works with an agent that can edit files, run a renderer, and inspect images. It also works by hand.

![Ember Core, Neon Beetle, and Void Battery at presentation size, 103 px, and 48 px](examples/preview.png)

## Use with an agent

Copy the entire `game-icon-art` folder into your agent's skills directory. For a chat or agent without skill discovery, clone or download the folder, give the agent access to it, and tell it to follow `SKILL.md`. If the agent cannot run commands, render locally and attach the comparison PNG so it can review the result.

Example prompt:

> Use the game-icon-art skill to draw a magnet drone icon for my shop. Match the two approved icons in my reference folder. The smallest slot is 48 px and the shop card uses 103 px on #232936. Show the draft beside those references at both sizes, revise it after looking at the comparison, and deliver the editable SVG plus a transparent 256 px PNG. Keep the art files separate from the live game.

## Render locally

From this folder, use a Python environment with PySide6 installed. If needed, create a virtual environment and install the dependency with `python -m pip install PySide6`. The renderer uses Qt's SVG support. Simple paths, gradients, and transforms are portable choices. If your project already uses another SVG renderer, use that and compare there.

```sh
python scripts/render_icons.py examples/ember-core.svg examples/neon-beetle.svg examples/void-battery.svg --sizes 48 103 256 --background '#232936' --out-dir rendered
```

Each input gets one transparent PNG per requested size. `comparison.png` shows all inputs together, one row per size, on the chosen background. To compare an old and new draft, or a draft and approved reference, pass them as additional inputs with distinct filenames. PNG references are supported and shown on the sheet, but only SVG inputs are exported. Preview references remain local.

The three included SVGs show the quality bar for this chunky shop style. The script reproduces their rendering and dimensions. New designs still depend on the model, the quality of the supplied references, and whether someone checks the result at its real size. Use the preview as an acceptance check, not as a promise that every first draft will match.
