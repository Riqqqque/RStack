---
name: minecraft-plugin-skill
description: Design and review Minecraft plugin chest GUIs and player-facing formatting, and check that menu hints and commands do what they say. Use for statistics pages, multi-stat item lore, item names, buttons, command output, status colors, setting values, help, descriptions, action bars, Bedrock forms and permission-aware interactions in Calcite, Paper or similar APIs.
---

# Minecraft Plugin Skill

Use Rique's VeinMiner styling as a starting point. Preserve an existing layout he likes. Adapt icons, labels and spacing to the plugin.

## Commands and plugin messages

Apply these rules to every player and administrator command, both aliases, command descriptions, status summaries, help, usage, confirmations, warnings, validation errors and action bars. Apply the same label rules to forms and menu descriptions. For text-only changes, skip the layout question.

- Present a field as `Label: Value`. Use Title Case for every label, including the final field. Keep short middle connectors lowercase, as in `Blocks per Point`. Preserve acronyms such as `XP`.
- Separate fields and short heading summaries with a plain ASCII vertical bar (U+007C) and one space on each side, as in `Mode: Sneak | Server Cap: 16`. Keep it unbolded. In Minecraft Java 26.4.1 the default font gives it a one-pixel stroke. Avoid the thicker U+2502 box-drawing line, bullets and padded columns. Split long help and admin summaries into related lines.
- Show choices as `Sneak`, `Always` or `OFF`. Use `ON` and `OFF` for toggle values. Title Case display names such as `Diamond, Netherite`. Keep actual commands, arguments, examples, autocomplete values, registry IDs and permission nodes in their exact executable form. A literal pipe inside a syntax placeholder such as `<on|off>` denotes alternatives.
- Keep full explanations and error sentences in sentence case with punctuation. Use Title Case for short headings, actions and state labels. Keep chest titles such as `Mode - Sneak` and lore bullets as specified below. Give status labels in descriptions the same capitalization and colon spacing as chat.
- Check decoded player-visible text for both roles and aliases, including disabled options, invalid arguments, long and multi-word labels, and the last field. Verify that help respects dynamic caps and hides privileged controls from ordinary players.

### Help, commands and usage hints

Use these colors for every plugin. Review all player-facing command paths, including help returned after invalid input, examples, suggestions, menu recovery messages and quick-command lore.

- Use aqua for command headings and labels, including the colon. Render the entire command in green, from the slash through the last argument. Include aliases, examples, subcommands, namespaced IDs and literal placeholders such as `<on|off>`.
- Keep commands green inside sentences too. Restore the surrounding color before punctuation or explanations. Use gray for the thin ` | ` divider and short connectors such as “or”. Keep any unspaced pipe inside a syntax placeholder green.
- Distinguish input from state. In `/vm feedback off` the entire command is green. In `Feedback: OFF` the value is red. Preserve the spelling and case of commands. Keep warning or error text distinct from the command that fixes it.
- Use the platform's supported text components. Escape angle brackets and dynamic values as literal text. For example, pass `/vm mode <sneak|always|off>` through `Text.plain(...).markup` before adding a green tag in Calcite. Keep plain strings on surfaces without rich text support.
- Verify the actual colors and visible text for direct help, invalid-command usage, both roles and aliases. Check the first and last commands, dynamic limits and placeholders. Ensure ordinary players see only permitted options.

### Clickable help

Make green commands in chat help, command examples, usage fallbacks and suggestions fill the chat input for editing. The player decides whether to send it. Use Minecraft's `suggest_command` click action. Never use `run_command` for these links.

- Attach the click to the command span alone. Keep titles, separators, prose and ordinary green status values inert. A complete example suggests its exact command. An incomplete example such as `/vm mode <sneak|always|off>` suggests `/vm mode ` with one trailing space, no placeholder. A bare subcommand in an admin list includes the full command prefix when clicked.
- Construct suggestions from fixed command definitions and validated arguments. Keep translated text and custom display names independent of executable strings. Check permissions when showing help and again when executing the command.
- On Calcite Java 26.4.1, build literal component NBT with `click_event` containing `action = "suggest_command"` and `command = "/vm mode "`. Send it with `player_send` and overlay disabled. A colored markup string alone does not attach an event. On other platforms use their equivalent supported components. Keep commands readable and typeable on clients that lack clickable chat.
- Test both aliases, incomplete and complete commands, ordinary players, admins, changed labels and invalid input. Inspect exact click targets and trailing spaces. Check in a client that clicking fills the input without submitting it when available.

### Default setting colors for every plugin

Use Rique's approved VeinMiner palette for player and administrator status, setting summaries and change confirmations. Apply it consistently across aliases, including the last field.

- **Aqua** (`aqua`, `#55FFFF`) for the setting label, colon and following space.
- **Green** (`green`, `#55FF55`) for choices, numbers, lists and `ON`. Examples include `Sneak`, `2` and `Iron, Diamond`.
- **Red** (`red`, `#FF5555`) for `OFF`, including a disabled mode, reserve or tool category. Keep the words `ON` and `OFF` visible so color alone never carries the state.
- **Gray** (`gray`, `#AAAAAA`) for the thin, unbolded ` | ` between fields. Start the next label in aqua. Keep pipes inside command syntax literal.

Use a shared field and row formatter. Escape dynamic values before inserting them in markup. In Calcite, use `Text.plain(value).markup` for the value and `Text.parse` for the assembled row. Check the rendered colors or decoded components for both toggle states, a number, a named choice, the separator and the final label. Preserve the chest title and lore layout below.

Example with Calcite markup

```text
<aqua>Mode: <green>Sneak<gray> | <aqua>Limit: <green>2<gray> | <aqua>Footing: <green>ON<gray> | <aqua>Feedback: <red>OFF
```

Plain-text examples

```text
Mode: Sneak | Limit: 16 | Reserve: 1 | Footing: ON | Feedback: ON | Server Cap: 16
Player Block Cap: 16 | Extended Cap: 64 | Search Radius: 6
Instant XP: OFF | Command: /vm admin instant_xp on
```

## Choose the layout first

When designing a new menu, ask which layout the user prefers before arranging buttons. Offer spaced or compact controls and ask whether Back should be bottom-left or bottom-center. Reuse a layout already specified for this menu without asking again.

- Keep the glass border, distinctive control icons and arrow navigation across pages. For spaced menus, put four controls per interior row, leaving one empty slot between controls. In a five-row chest use 10, 12, 14, 16 then 19, 21, 23, 25 then 28, 30, 32, 34. The three gaps in each row stay empty. Start another page after 12 controls.
- Use a regular arrow for Back at 36 or 40 and bottom-right page arrows at 42 and 44. Hide unavailable directions. Verify navigation, the first and last page, and click routing after moving controls. VeinMiner uses this spaced layout for administrators, Back at 36, and its original compact personal menu.
- In a compact layout, retain clear grouping and a consistent footer. Keep the same spacing convention throughout a set of pages.

## Layout and visual language

- Use a chest size appropriate to the controls. For a settings screen, VeinMiner uses five rows of nine slots, a centered header in slot 4, primary controls in 11–15 and secondary actions in 29, 31 and 33. Center Back in 40 on deeper screens and use 38 and 42 for pagination. These are zero-based examples.
- Keep a clear interior. A thin black stained-glass frame with cyan corners, gold accents and hidden tooltips separates controls without creating clutter. Use representative items such as a compass for mode, shield for durability, bell for feedback and redstone for stop.
- Use bold aqua titles, warm gold values, soft gray explanations and mint hints. Reserve coral for stopping or destructive actions. Disable default italics. Keep states readable in text even without color. Avoid a warning banner above an ordinary settings menu.

## Writing the tooltip

1. Title Case the item name, headers, status labels and short action hints. Capitalize both sides of a slash. Keep short connectors like `to`, `of`, `and`, `the`, `in` and `for` lowercase inside a title. Preserve proper names, abbreviations, exact commands and identifiers. Examples include `Vein Mining`, `Break Speed`, `Current Vein Only`, `Click to Reset` and `Left / Right Click to Cycle`.
2. Put a one-word option on the title line with exactly one space on each side of a hyphen. Use `Mode - Sneak`, `Mode - Always` and `Break Speed - Instant`. Always capitalize ON and OFF in option titles, including `Minimum Reserve - OFF` and `Tool Reserve - OFF` when cycling between OFF and quantities. Never repeat an inline value in lore. Follow the combined title with one blank line before the description.
3. Keep quantities and long values on their own line under the title. For a quantity such as `- 4 Blocks per Point.` or `- 16 of 16 Blocks.`, keep the full value together. Start a quantity with a hyphen and one space, capitalize the unit, pluralize correctly and end with a period. Examples include `- 1 Use.`, `- 3 Uses.` and `- 8 of 16 Blocks.`. Keep nonnumeric subtitles such as `Current Vein Only` free of numeric punctuation.
4. Leave one blank lore line between the title/value block and explanation. Leave another before an action hint. Start with a blank lore line if the title has no subtitle. Never add trailing empty lines.
5. Use sentence case and punctuation for explanatory prose. A single thought has no bullet, even if it wraps. Prefix each of several independent thoughts or choices with `• `. Continue a wrapped thought on the next line without another bullet, with a small hanging indent. Use `label - explanation` with single spaces around the hyphen for choices. Avoid columns made from padded spaces.
6. Use short action labels when possible. A longer instruction stays a sentence and ends with a period, for example `Click to stop this vein.`. Use a fitting symbol only if it renders reliably. Describe the actual scope, restrictions and effects of a click.

### Sentence wrapping in lore

- Keep a complete sentence on one line whenever it fits. For example, show `• Sneak and swing to mark exposed blocks.` together. Never leave `blocks.` dangling on its own line.
- Use the available tooltip width and the rendered glyph widths, including the bullet and indent. Avoid a fixed character count. VeinMiner targets about 280 Minecraft GUI pixels per line with the default Java font, reserving 8 for bullet or indent. Adjust for the client and font when needed.
- If an explanation is genuinely long, split at a natural phrase boundary and balance the lines. Keep at least two words on the last line whenever possible. Keep commands, short labels and units together. Use a hanging indent for wrapped bullets. Keep separate thoughts separate, and preserve the intentional title, value and blank lines above.
- Review all tooltips using the shared formatter, including translated and customized lore. Check narrow screens and GUI scales. Test the exact displayed lines for short sentences and the continuation lines of longer ones. Joining the lines before checking hides wrapping mistakes.

### Hints must match what happens

Treat every command, menu and setting named in lore, forms, chat or help as a promise. Rique found VeinMiner lore that said `Use /vm admin for the world list.`, while that command only opened the menu he was already in, and no per-world control existed.

- Run each command exactly as the text shows it, from the screen that shows it. It must open or print the thing it names. Name the full command that does the job, such as `/vm admin help` for commands. Never point back to the screen the player is already on.
- If lore mentions a list or setting, the player must be able to see and change it from that button or from the named command. Prefer opening it with the click. Build the missing control or remove the hint.
- Check that a label covers its real scope. A button that only changes the current world cannot stand in for per-world control. Offer a page with every known entry and mark the current one.
- Compare each description with the code: ON and OFF effects, which roles are affected, limits, units, what stays saved and what a click changes. Recheck old lore whenever behavior, defaults, commands or navigation change, in every language and on Bedrock forms.
- Before finishing, list every `/command` in player-facing text with the screen it appears on and its verified result. Add a test that runs the commands named in lore and checks the page or output they promise.

## Statistics pages and item lore

Use Rique's approved VeinMiner statistics layout by default across plugins. Treat this as an existing layout choice. Adapt the metrics and icons to the plugin.

- In a five-row chest, keep the glass frame and use a gold header in slot 4. Show the current time range on its own line under `Statistics`. Use the header to refresh when supported.
- Center six distinct icons in two rows of three, at slots 11, 13, 15 and 20, 22, 24. Leave the gaps empty. Keep the same metric in each slot as the range changes. VeinMiner shows Veins Mined, Total Blocks and Largest Vein above Extra Blocks, XP Generated and Durability Used.
- Put Back at 36. When there are multiple ranges, use a clock at 31 for `Time Range`. Left and right clicks cycle in opposite directions. VeinMiner uses Lifetime, This Session and Last Vein.
- Give each statistic a bold aqua Title Case heading (`#64E3DE`). Put its warm gold value (`#FFCF72`) on the very next line, without bold or italics. Use a hyphen, one space, the number and a final period, including for zero. Keep bare counts simple when the heading already identifies the unit.
- When one item reports several statistics, use its item name as the first heading. For each additional statistic, put a new lore heading immediately below the previous value, styled exactly like the item name. Follow it with its own value line. Never stack unlabeled numbers, insert blank lines between pairs or use bullets for values.
- After the last pair, leave one blank line before any explanation. Use the usual gray prose and mint action hints. Check the rendered or decoded tooltip for zero, larger values, multiple pairs, translated headings and correct ordering in every time range.

Example of three statistics on one item

```text
XP Generated
- 0.
XP Used for Mending
- 0.
XP Collected
- 0.
```

## Built-in item details

- Use only the icon, title, plugin lore and deliberate effects of a menu button. Suppress vanilla details such as rocket flight duration, armor attributes and enchantment lines. On modern Java use the item stack's `minecraft:tooltip_display.hidden_components` with the relevant component IDs, including `minecraft:fireworks` for rockets. Never hide `minecraft:custom_name` or `minecraft:lore`. Reserve `hide_tooltip` for decorative filler.
- Apply this through the shared button renderer, including dynamic icons. Keep the original gameplay items untouched. Verify the visible title, lore and hidden component IDs in the target protocol or client, including a rocket.

## Examples

```text
Mining Feedback - ON

Shows a count and stop reason
above your hotbar.

Click to Toggle
```

```text
Mode - Sneak

• Sneak - Sneak to start a vein.
• Always - Mine without sneaking.
• Off - Mine one block at a time.

Left / Right Click to Cycle
```

```text
Tool Reserve
- 1 Use.

Protects your last use, even when
you mine a single block.

Left / Right Click to Cycle
```

```text
Stop Mining
Current Vein Only

• Stops requesting extra blocks.
• Your mode stays the same.

Click to stop this vein.
```

```text
Minimum Reserve - OFF

Players can choose any reserve.

Left / Right Click to Cycle
```

```text
Food Efficiency
- 4 Blocks per Point.

Higher values cost less food.
```

## Interaction and verification

- Keep the current window and pointer position when a setting changes. Update the existing slots through the server API where supported. Avoid opening a new screen for unchanged settings, informational clicks or actions with no visible change. Test repeated changes and check whether the window ID changes. Calcite API 1.2 at 7108a466 exposes only a read-only click snapshot. If a host lacks in-place updates, document the limitation and keep the displayed values accurate.
- On Calcite API 1.4 with tracked views (tested at 1518cb5c), call `inventory_track_virtual` once in the opening callback. Keep the view ID in the player's session, never an inventory handle. Handle `virtual_menu` for the matching player and view. On an accepted click, recheck permissions and stale state, then use `inventory_edit_virtual` and `inventory_set` for the top slots. Reuse the same tracked view for every same-size page, including Back, Next, Previous, settings, category drill-downs and confirmation screens. Keep a fixed chest title and identify the current page with the top-center icon. Clear previous controls, restore footer panes and draw the next page in one edit. Recheck destination permissions and store the new page for subsequent clicks. A cancelled `inventory_click` suppresses the tracked callback. Discard closed and rejected views without clearing a newer replacement. Clear session references after disconnect, reload and hot restart.
- Test a changed value, an unchanged click, stale client state followed by a valid click, and full navigation round trips including Back. Verify empty gaps and inactive arrows after page changes. Check for unexpected open-screen packets as well as window ID changes. A packet test verifies the refresh mechanism. Check pointer feel in the actual client.

- Drive lore from the effective settings. Explain caps, owner locks and conditional behavior. Keep the menu, text commands and any Bedrock form on the same validation and save path. Refresh after a change.
- Show only permitted actions. Recheck authorization at execution, including commands, aliases, stale menus and form replies. Filter suggestions by the same permissions. Test a regular player, an administrator and a revoked permission.
- Use the host's supported virtual menu API. Bind clicks to the current player and menu, verify slot and click type, protect displayed items against movement and reject stale state. Avoid reacting to unrelated inventories. Confirm destructive resets.
- Check actual rendered text or decoded client packets. Exercise left and right click, navigation, close/reopen, singular/plural values, both toggle states and narrow screens. Distinguish a packet test from a visual client review.

