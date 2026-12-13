# Toybox Editor Building

Build your own patches for the Toybox Editor, the modular patcher inside every Toybox Audio plugin, with the help of an AI assistant. Covers Mega Tune, Thump One and Buzz Zone.

## For AI assistants

Read the guide for the task in full before writing anything. Each guide ends with an END line; many web tools only return the first part of a long file, so if you can't see that line, ask the user to download the file and attach it to the chat, and don't guess names.

| Task | Read | Ends with |
|---|---|---|
| A patch or preset (Thump One, Buzz Zone), or a Mega Tune Mode | https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/toybox-building.md (about 30,000 words) | `<!-- END OF TOYBOX-BUILDING -->` |
| A Utility Strip panel or keyboard trigger | https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/toybox-panels.md | `<!-- END OF TOYBOX-PANELS -->` |
| A custom GUI, a reskin, or a new instrument or effect with its own front panel | https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/toybox-gui.md, plus toybox-building.md for the patch | `<!-- END OF TOYBOX-GUI -->` |

Reference files the guides point to: https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/toybox-gui-library.md (every GUI item and property, long: read the sections you need), https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/toybox-parameters.md (each plugin's parameter ids). Examples are in `examples/` and the checking tools in `tools/`; any file here can be fetched as https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/<path> (spaces as `%20`).

**If you can't fetch the files** (an error, or a file that stops before its END line), don't guess: ask the user to attach these from this page, all in one message. Each is a file in this repository that they can download with the **Download raw file** button on its GitHub page, or they can attach the whole repository as a zip (**Code > Download ZIP**) if you can open zip files.

| Task | Files to ask for |
|---|---|
| A Mega Tune Mode | `toybox-building.md`, and one example Mode from `examples/mega-tune/` (such as `Harmony--Harmony.mode`) |
| A Thump One or Buzz Zone patch or preset | `toybox-building.md`, and `templates/Thump One Template.preset` or `templates/Buzz Zone Template.preset` |
| A Utility Strip panel or trigger | `toybox-panels.md`, and one or two similar panels from `examples/panels/` |
| A custom GUI or reskin | `toybox-gui.md`, and the plugin's template from `templates/gui/` (such as `Mega Tune GUI Template.preset`) |
| A new instrument or effect with its own GUI | everything for a custom GUI, plus `toybox-building.md` |

Tell the user the exact file names. `toybox-gui-library.md` (every GUI item) and `toybox-parameters.md` (parameter ids) help with GUIs but aren't required: section 9 of `toybox-gui.md` lists the built-in images and fonts, and the templates and examples show the parameters.

**Deliver a file.** Give the user one complete, downloadable file (`<Name>.mode`, `<Name>.preset` or `<Name>.xml`), named as the guide says. If you can't create files, give the whole file in a single code block and tell the user the exact file name to save it as.

## For people

Paste the link to this page into a chat with your AI assistant (ChatGPT, Claude, Gemini and so on), and say which plugin it's for and what you want. Describe the sound and what the controls should do (for Mega Tune, the five Effect and Tweak knobs). For example:

> Build me a Mega Tune Mode for a barber shop quartet: the lead plus tenor, baritone and bass voices in close harmony, each with its own voice character. The baritone should change note less often than the others. Knobs: Blend, Voicing, Formant, Baritone Lag, Space. https://github.com/freeeco/toybox-editor-building

If the AI can't open the link, or its file doesn't load, attach the files instead, with the same request. An assistant that can run code can take the whole repository: **Code > Download ZIP** above, then attach the zip. Otherwise attach the files for the job: **toybox-building.md** (patches, presets and Mega Tune Modes), **toybox-panels.md** (panels and triggers), or for a new GUI or reskin **toybox-gui.md** plus the plugin's template from `templates/gui/` (and toybox-building.md too if it includes a new patch).

The AI gives you a file (or text to save as a file with the name it gives):

- **Mega Tune**: a `.mode` file. In Mega Tune, open the Mode menu and choose **Manage Modes > Load Mode...**, or put the file in the Modes folder (**Manage Modes > Open Modes Folder**) and it appears in the Mode menu.
- **Thump One and Buzz Zone**: a `.preset` file. Open the preset menu, choose **Manage Presets > Open Presets Folder**, put the file there and pick it from the preset menu. Open the Editor to see the patch and turn its controls.

- **A Utility Strip panel**: an `.xml` file. Put it in the plugin's Panels folder (macOS `~/Library/Application Support/Toybox/<Plugin>/Panels/`, Windows `%LOCALAPPDATA%\Toybox\<Plugin>\Panels\`), then click an empty part of the Utility Strip and choose it from **Add Panel**. For panels, link the AI to this page and ask for a panel, for example: *Build me a Utility Strip panel that slowly moves any parameter up and down in time with the song, with Rate, Depth and Start knobs.*

- **A custom GUI or new instrument**: a `.preset` file, loaded like any preset. For example: *Make me a vintage-style monosynth for Thump One with its own front panel: two oscillators, a filter with resonance, a filter envelope and glide.* Loading a normal preset afterwards brings the standard GUI back.

Each plugin's manual explains its Editor in detail.

## What's here

| | |
|---|---|
| `toybox-building.md` | The full building reference: patch rules, Mega Tune's base patch and controls, recipes, the module reference and a complete example |
| `examples/mega-tune/` | Every factory Mega Tune Mode, to learn from or adapt |
| `examples/thump-one/`, `examples/buzz-zone/` | Example presets for Thump One (its factory Editor Demos) and Buzz Zone |
| `toybox-panels.md` | The Utility Strip panel reference: panel file rules, engines, Calculator expressions, controls, layout and loading |
| `examples/panels/` | The factory Utility Strip panels, in their menu folders |
| `examples/triggers/` | The factory keyboard trigger files (Thump One, Buzz Zone and FM Zone) |
| `toybox-gui.md` | Custom GUIs and new instruments: how a GUI preset works, what it must contain, layout, controls, each plugin's images and fonts |
| `toybox-gui-library.md` | Every GUI item type and property |
| `toybox-parameters.md` | The parameters each plugin's GUI shows |
| `templates/gui/` | The starting GUI preset for each plugin |
| `examples/knobs/` | Ready-made knob filmstrips to embed in a custom GUI, with a contact sheet |
| `examples/gui/` | Each plugin's own GUI (its Root view), to learn the style from or reskin |
| `examples/strip-presets/` | Factory Utility Strip presets (several panels saved together) |
| `templates/` | The starting preset for each plugin, which an AI builds Thump One and Buzz Zone presets from |
| `tools/check_mode.py` | Checks a Mode or preset for wiring and format mistakes (Python 3) |
| `tools/check_gui.py` | Checks a custom GUI preset, including its patch (Python 3; reads `gui-assets.json`) |
| `gui-assets.json` | Each plugin's parameter ids and built-in images, SVGs and fonts, for the checker |
| `tools/embed_resource.py` | Embeds your own files (knob filmstrips, images, SVGs, text files) in a preset (Python 3) |
| `tools/blender_knob.py` | Renders a knob filmstrip with Blender's Python module, to embed in a preset |
| `tools/finish_strip.py` | Turns rendered frames into a small, clean filmstrip PNG (Python 3, Pillow) |
| `tools/check_panel.py` | Checks a Utility Strip panel or trigger file (Python 3) |
