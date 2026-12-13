# Toybox Editor Building

Build your own patches for the Toybox Editor, the modular patcher inside every Toybox Audio plugin, with the help of an AI assistant. Covers Mega Tune, Thump One and Buzz Zone.

## For AI assistants

Everything you need is in one file, **toybox-building.md**. Read all of it before writing anything:

https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/toybox-building.md

That file is long (about 30,000 words) and ends with the line `<!-- END OF TOYBOX-BUILDING -->`. Many web tools only return the first part of a long file. If you can't see that last line, ask the user to download `toybox-building.md` and attach it to the chat, and don't guess module or port names. Example patches for each plugin are in `examples/`, and `tools/check_mode.py` checks a finished file.

## For people

Paste the link to this page into a chat with your AI assistant (ChatGPT, Claude, Gemini and so on), and say which plugin it's for and what you want. Describe the sound and what the controls should do (for Mega Tune, the five Effect and Tweak knobs). For example:

> Build me a Mega Tune Mode for a barber shop quartet: the lead plus tenor, baritone and bass voices in close harmony, each with its own voice character. The baritone should change note less often than the others. Knobs: Blend, Voicing, Formant, Baritone Lag, Space. https://github.com/freeeco/toybox-editor-building

If the AI can't open the link, or its answer doesn't load, download **toybox-building.md** from this page and attach it to the chat with the same request. Attaching works with any AI assistant.

To load the result:

- **Mega Tune**: copy the XML the AI gives you, then open the Mode menu and choose **Manage Modes > Paste Mode**. If you like it, keep it with **Manage Modes > Save Mode As**.
- **Thump One and Buzz Zone**: copy the XML, open the Editor (**Open Editor Window** in the Settings menu), click an empty part of the canvas and press Command+V (Ctrl+V on Windows). Save the preset to keep it.

Each plugin's manual explains its Editor in detail.

## What's here

| | |
|---|---|
| `toybox-building.md` | The full building reference: patch rules, Mega Tune's base patch and controls, recipes, the module reference and a complete example |
| `examples/mega-tune/` | Every factory Mega Tune Mode, to learn from or adapt |
| `examples/thump-one/`, `examples/buzz-zone/` | Example patches for Thump One and Buzz Zone |
| `tools/check_mode.py` | Checks a Mode or patch for wiring and format mistakes (Python 3) |
