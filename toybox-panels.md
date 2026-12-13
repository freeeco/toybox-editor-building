# Toybox Panel Building Reference

How to build **panels** for the Utility Strip, the row of small modules along the bottom of every Toybox Audio plugin (Thump One, Buzz Zone, Mega Tune and the rest). A panel is a compact unit with its own controls: an LFO or envelope that moves a plugin control, a MIDI note effect (transpose, arpeggiator, humanize), a CC mapper, a snapshot selector. The same panel file works in every Toybox plugin.

This file is separate from `toybox-building.md`, which covers patches in the Editor (audio modules and cables). Panels are built from a different set of parts: GUI controls plus MIDI and modulation engines (Calculator, Generator, LFO, Envelope, Mapper and so on) that run inside the plugin's MIDI and parameter system.

## For AI assistants: read this first

- **Read the whole file before writing anything.** Its last line is `<!-- END OF TOYBOX-PANELS -->`. If you can't see that line, your tool cut the file short: ask the user to download `toybox-panels.md` and attach it to the chat.
- **What to deliver.** One complete panel file, `<Panel Name>.xml`, written out in full with no `...` placeholders. If you can create downloadable files, deliver it as a file; otherwise give it as a single `xml` code block and tell the user to save it with that exact name.
- **Build by adapting.** `examples/panels/` in the repository is the plugins' own panel library, 138 panels in folders (`examples/triggers/` has the keyboard trigger versions). Start from the closest one and copy its structure, layout values and definitions strings exactly; change only what the new panel needs. The examples are older than some of the rules below: section 15 lists the differences, and where they disagree, follow this guide.
- **Check it.** `tools/check_panel.py` checks a finished panel for format and wiring mistakes (Python 3: `python3 tools/check_panel.py "My Panel.xml"`). Run it if you can run code.
- **How the user loads it.** Put the file in the plugin's Panels folder, in a folder of their choice: `~/Library/Application Support/Toybox/<Plugin>/Panels/` on macOS, `%LOCALAPPDATA%\Toybox\<Plugin>\Panels\` on Windows (`<Plugin>` is the plugin's name, for example `Thump One`). Then click an empty part of the Utility Strip and choose **Add Panel**: the menu lists every panel in that folder, with each subfolder as a submenu. A panel file in that folder can also be dragged straight onto the Strip. Keyboard trigger files go in the `Triggers` folder next to it.
- Run the Checklist (section 16) before answering.

---

## 1. What a panel is

A panel file is one XML snippet. Its root is a `<View>` holding three kinds of child:

1. **Engine nodes** that do the work: `Calculator`, `Generator`, `LFO`, `Envelope`, `Mapper`, `Mseg`, `Arpeggiator`, `Evaluate`. They read and write **values** (named properties such as `panel:Rate_val_839670160478`), MIDI, and plugin parameters.
2. **GUI nodes** the player sees: the background `Rectangle`, rows of `Text` labels and `PropertyControl` knobs and menus, choosers for picking a parameter.
3. Optionally `OutputPort` / `InputPort` lines that show a value as a port when the panel is viewed in the Editor canvas.

Engines usually come first, then the GUI (the order inside the View doesn't change how they run). Controls write values; engines read them. Panels have no audio cables: everything travels as values, MIDI and parameter changes.

## 2. File format

- UTF-8 with no byte order mark. First line `<?xml version="1.0" encoding="UTF-8"?>`, then one blank line, then the root.
- CRLF line endings with a trailing CRLF.
- Plain ASCII only: a plain hyphen `-`, never typographic dashes or minus signs.
- In attribute values, escape `&` as `&amp;` and `<` as `&lt;`. Nothing else needs escaping.
- The file must parse as XML.

## 3. Structure and ids

- **One top-level node**: ship the panel `<View>` bare, as the root (many examples wrap a single View in `<_multiCopy>`; that works too). **More than one** top-level node (a panel plus its keyboard trigger, section 7): wrap them in `<_multiCopy>` ... `</_multiCopy>`.
- **Every top-level node shares the same `id`: the panel's name** (`id="Fixed Velocity"`). That is how a panel's parts are kept together for deleting and saving. Nested nodes get their own distinct, descriptive ids.
- Engine nodes are children of the panel View, before the GUI nodes. An engine node outside the View is malformed.
- Panel root View attributes: `padding="6" display="contents"`, `min-width` and `max-width` both set to the panel width (section 12), plus `canvas-viewport="1" hide-canvas-header="1" max-height="160"` so the panel shows live in the Editor canvas.
- Don't end an id in a space and a number in brackets (`" (2)"`): that shape is read as a duplicate counter. An id ending in `[global]` marks a panel that may only exist once.

**Control ids** (`PropertyControl`, choosers): `Long Name--Short Name`, the short half up to about 10 characters, for example `Octave Mode--Oct Mode`, `Start--Start`. Every control gets its own id. Title Case, no `Knob` / `Menu` suffix. Layout views keep their standard ids (`Controls`, `Spacer`, `Label`, `Menu Item`, `Knob-Item`, `Blank`).

## 4. Names, unique stamps and values

- **Attribute names** are lower case with hyphens: `control-type`, `input-low-note`.
- **Value names** use underscores and no hyphens, because expressions read `-` as minus: `panel:Rate_val_839670160478`. (Some older factory panels have hyphens in value names; they work when only referenced through attributes, but write new ones with underscores.)
- Value families inside a panel: `panel:Name_val_<stamp>` (a control's value), `panel:Name_out_<stamp>` (a Calculator output), `panel:Name_state_<stamp>` (a chooser's raw state), `panel:Name_index_<stamp>` (a menu index).
- **Node identities** (the `...-uid` attributes): `Calculator_<stamp>`, `LFO_<stamp>`, `Gen_<stamp>`, `Mapper_<stamp>`, `Envelope_<stamp>`, `view_<stamp>`, `cable_<stamp>`, `MidiTrigger_<stamp>`, and so on: the node type, an underscore, a stamp.
- A **stamp** is a run of at least 5 digits at the very end of the name, normally milliseconds since 2000-01-01 UTC (12 digits). Give every node and value its own, counting up by 1 from one starting number. The plugin re-stamps them when a panel is added, so clashes with other panels don't matter; references inside one panel are re-stamped together and stay connected.
- **Value names inside a Calculator `expression` are not re-stamped.** A panel's own values must reach a Calculator through its `input-a-value` ... `input-d-value` attributes and appear in the expression as `a` ... `d`. Only fixed global names such as `system:...` may be written inside an expression.
- Global values a panel can read: `panel:enable` (1 while the Utility Strip is switched on), `playhead:timeInBars`, `playhead:bpm`, `system:snapshot_morph_time_ms` and others seen in the examples. Inside a Calculator expression, `transport_playing` is 1 while the song plays.

## 5. Processing order: bands and position

MIDI-processing engines run in an order set by two attributes:

- `process-band`: `before_triggers` (before the keyboard triggers read the MIDI), `after_triggers` (the default, right for almost everything, CC output included) or `after_sequencers` (after the plugin's sequencers, for panels that must see their notes).
- `position`: order inside the band, counting from 0 within the panel, lower first. A panel with one MIDI engine uses `position="0"`; with three, `0`, `1`, `2` with no gaps. Keep all of a panel's MIDI engines in the same band. The Strip renumbers positions from the panel order when a panel is added, so these only set the order inside the panel.
- A message-thread Calculator (no `enable-midi`) takes no position or band. MidiTriggers have no band.
- Gate every engine with `enabled="panel:enable"`, so switching the Utility Strip off stops it (every factory panel does this). For a panel's own on/off or pause switch, multiply in a Calculator (`expression="(1-a)*b"` with `a` = the pause value, `b` = `panel:enable`) and feed the result to `enabled`, as the Parameter LFO panel does.
- An engine that feeds another through a cable (section 6) sits at a lower position in the same band.

## 6. Cables between engines

- `input-buffer-uid` / `output-buffer-uid` choose which MIDI stream an engine reads and writes. Empty (or missing) is the main stream. Name an internal cable `cable_<stamp>` (older examples use `Routing_<stamp>`; both work). `Routing_start-a` ... `Routing_end-e` are the Strip's shared routing lanes, used by the routing template panels in `Utilities/Templates/`; leave them to those.
- Writing to another stream copies the engine's whole processed output there and leaves the source alone: a duplicator, not a router.
- `merge-midi-output="0"` replaces the destination stream, `"1"` adds to it.
- Use a cable for note traffic that must not reach the main stream (index notes, internal gates). A MIDI-mode Calculator in tap mode with `expression="dont_output"` is the lightweight wire node; a Mapper is too heavy to use as a plain connector.

## 7. Keyboard triggers (MidiTrigger)

A **MidiTrigger** reserves a range of keys on the plugin's keyboard for a panel: the keys then select something (a parameter value, a snapshot, a value) instead of playing notes. Panels that use one are the "trigger" versions (the plugins keep these in a separate Triggers folder); ordinary panels don't need one.

- Identity: `miditrigger-uid="MidiTrigger_<stamp>"`.
- A trigger that places a coloured key range on the keyboard is a **top-level sibling** of the panel View with the same `id`, so the file is wrapped in `<_multiCopy>`; put the trigger just before the View. One placement trigger per panel.
- `trigger-label`: short capitals, up to 9 characters (`LFO`, `C-ENV`, `STEP`). `trigger-colour`: `ffRRGGBB`, a darker shade of the panel background.
- `select-low-note-value` / `select-high-note-value`: the key range as note numbers (the player can drag it on the keyboard). New trigger panels use 36 and 59, and the engine that reads the notes uses the same range in `input-low-note` / `input-high-note`. Never make a range of one note below 12: that shape is reserved.
- `consume-mode-value`: `1` for keys that should be eaten (not played), `0` for pass-through and CC listeners.
- `select-enabled-value="panel:enable"` (some examples use `sequence:midi_playback`, which only exists in plugins with sequencers). `midi-channel-value="0"` is any channel.
- `select-type-value`: `0` parameter (writes the parameter in its own units: bind `select-start-value` and `select-max-value` to the chooser's published min and max), `1` snapshot, `2` value (each key writes its index to `select-value-id`; map indexes with a `select(a, v0, v1, ...)` Calculator), `3` sequence step.
- For `select-type-value="0"` (parameter), always write `select-start-value` and `select-max-value`: an explicit `select-max-value="0"` means a literal zero. Value triggers (`2`) write the key's index, 0 for the lowest key, and the examples leave start and max out.
- A key that runs a command (Undo, Panic, Next Preset...) with no panel is a bare `<MidiTrigger>` root using `trigger-trigger="<command>"`, `trigger-low-note-value` / `trigger-high-note-value` and `trigger-enabled-value="panel:enable"`. `examples/triggers/Commands (No Panel)/` has every command.

## 8. Calculator

The Calculator evaluates an expression on up to four inputs and publishes the result.

**Inputs and evaluation**
- Four inputs only: `a` to `d`, from `input-a-value` ... `input-d-value`. There is no `e` (a few Custom Envelope examples use `input-e-value`; it reads 0 there): split the work across Calculators.
- Outputs: `output-value-1` (and `output-value-2`), `output-value-inverted` (writes 1 minus the result), `bang-value-1` (a short pulse on every update), `output-parameter` (writes a plugin parameter).
- Inputs take value names, not bare numbers (write numbers in the expression itself).
- A message-thread Calculator evaluates when the panel loads and whenever an input changes. `only-input-a-hot="1"` re-evaluates on `a` only; `input-a-bangs="1"` treats `a` as a trigger; `dont-init="1"` skips the first evaluation.
- An input bound to `playhead:timeInBars` makes the Calculator tick with the song.
- Scale knob ranges with a Calculator (`expression="a*0.05"`), not by giving a knob an odd range.

**MIDI mode** (`enable-midi="1"`)
- `midi-filter`: a comma list of `note` (default), `cc`, `pitchbend`, `aftertouch`, `polyphonic-aftertouch`. Other events pass through untouched.
- `destination`: `note`, `vel` or `channel`. To write a CC value or a pitch bend, write `vel`.
- `consume-mode` (Calculator in MIDI mode): `0` merge (notes only), `1` replace matching events (default), `2` block everything matched, `3` tap (everything passes; the expression only drives the outputs). The other engines use a different set (section 9).
- Returning `dont_output` drops the event. A velocity of 0 or less, a note below 0 or a channel below 1 drops a note; a CC, bend or aftertouch value of 0 is valid.
- Reading a CC without changing it: tap mode with `select(equal_to(cc_number, a), dont_output, cc_value)`.
- Dynamic values must arrive through `a` to `d`.
- A MIDI-mode Calculator doesn't write a plugin parameter: publish to a value and let a Generator write the parameter.
- Keep a written velocity between 1 and 127, for example `clip(round(vel*a),1,127)`. Engines pair note-offs with their note-ons: if a note-on is dropped, its note-off is dropped too.

**Expression language**
- Functions: `abs and clip clip_max clip_min cos count degrees_to_radians equal_to exp2 greater_than greater_than_or_equal less_than less_than_or_equal lin_interp log2 max min mix modulo not not_equal_to or radians_to_degrees random_drift random_integer random_walk round round_down round_up scale select sin square_root tan wrap`.
- Symbols: `a b c d random pi previous_a previous_b previous_c previous_d previous_output system_time transport_bars transport_seconds transport_playing bpm dont_output shift_is_down control_is_down`, and in MIDI mode `note`, `vel`, `channel`, `cc_number`, `cc_value`, `pitchbend` (0 to 16383), `at_number`, `at_pressure`.
- There is no `pow`: use `exp2(n*x)`.
- `select(i, v0, v1, ...)` picks by index, so the second argument is the value for 0. As a condition: `select(equal_to(x,y), <if false>, <if true>)`.
- `modulo()` is for whole numbers; use `wrap()` for continuous values. Bar phase: `wrap(a,b)/b` with `a` = `playhead:timeInBars`.
- `scale(in, inMin, inMax, outMin, outMax)`; guard equal bounds with `scale(a,b,c+equal_to(b,c),0,1)`.
- An unknown symbol silently reads 0, so check every name.

## 9. Engines

Every engine takes `enabled`, `position`, `process-band`, its own `...-uid`, and most take `consume-mode`, `input-low-note` / `input-high-note` (the keys it reacts to) and `midi-channel`. Most numeric attributes take either a number or a value name, so a control can drive them. Mode numbers below are the literal values to write.

**`consume-mode` for Mapper, Arpeggiator, LFO, Envelope and Generator**: `0` pass every input note through, `1` block the notes in its key range and pass the rest, `2` block all input notes.

**Key and scale** (Mapper, Generator): `key` `0` C to `11` B; `scale` `0` none, `1` major, `2` minor, `3` major pentatonic, `4` minor pentatonic, `5` harmonic minor, `6` Phrygian, `7` Freygish.

**Mapper** turns each note into a chord or gesture (also delay, strum and arp).
- `chord`: comma list of semitone offsets that replace the note (`0,4,7`; include `0` to keep the played note), or a pipe-separated bank (`0,4,7|0,3,7`) picked by `select-chord`.
- `chord-mode`: `0` single note, `1` straight (all notes together, after `delay`), `2` strum, `3` arp, `4` strum loud first, `5` strum loud last, `6` strum over an octave, `7` over 2 octaves, `8` looping arp.
- `direction` (order through the chord list): `0` down, `1` up, `2` down-up, `3` up-down, `4` down faster, `5` down slower, `6` random order, `7` random order and timing.
- `inversion`: `0` off, `1` to `6` first/second inversions up or down an octave, `7`/`8` the played note an octave up/down, `9` spread, `10` random each note.
- `delay` (strum length, or step time for arps) with `sync-to-host` `0` seconds / `1` bars; `gate-length`, `swing`, `quantize-trigger` (arp and loop modes).
- `transpose-semitones`, `note-probability` (0 to 1, chance a note plays), `note-velocity` (a fixed velocity; 0 keeps the played one), `snap-to-scale` / `snap-input-to-scale` with `key` and `scale`.
- `delay-input-for-settle` (default 1) waits a moment so a value changed by the same key press can settle; set `0` when nothing changes at the same time.

**Arpeggiator** arpeggiates held notes.
- `direction`: `0` up, `1` down, `2` up-down, `3` down-up, `4` as played, `5` random, `6` random walk, `7` chord.
- `octaves` 1 to 4, `octave-mode` `0` pool / `1` per octave.
- `pattern`: `0` straight, `1` accent first, `2` offbeat accent, `3` build, `4` fade, `5` rest every 4th, `6` syncopated, `7` offbeats, `8` sparse, `9` stutter, `10` pedal low, `11` pedal high, `12` converge, `13` diverge, `14` zigzag, `15` build and rest (9 to 14 replace `direction`).
- `rate` with `sync-to-host` (`0` seconds / `1` bars), `gate-length` (0.01 to 2, above 1 is legato), `swing`, `hold-mode` (`0` off, `1` latch, `2` toggle), `velocity-mode` (`0` from the pattern, `1` as played, `2` fixed 100), `retrigger-mode` (`0` restart on new notes, `1` lock to the song grid).

**Generator** turns a value into notes, a CC, pitch bend or a parameter.
- `input-value` (the value to follow), `input-min-value` / `input-max-value` (its range, default 0 to 1), `min-value` / `max-value` (the output range).
- `note-mode`: `0` off (CC or parameter), `1` gate, `2` steps, `3` up, `4` down, `5` up-down, `6` contour, `7` euclidean; `note-number-min` / `note-number-max`, `note-count`, `key`, `scale`.
- Output: `parameter` (set through a chooser, section 10), or `cc-number` with `midi-channel`, or `pitchbend-enable="1"` with `min-value="0" max-value="16383"`.
- Smoothing: `smooth-mode` `0` off, `1` linear, `2` exponential, with `smooth-ms` (or `smooth-up-ms` / `smooth-down-ms`).

**LFO** writes an oscillator to a parameter, a CC, pitch bend, a value or notes.
- `waveform`: `0` sine, `1` triangle, `2` square, `3` saw up, `4` saw down, `5` sample and hold, `6` random walk. Write the number (or a value name holding it); a few examples have words such as `triangle` there, which are read as a value name.
- `frequency`: Hz, or cycles per bar when `sync-to-host="1"` (so 4 bars = 0.25, 1 bar = 1, 1/4 = 4, 1/16 = 16). `pulse-width` (0 to 1, shapes triangle and square; 0.5 is symmetrical), `phase-offset` (0 to 1).
- `trigger-mode` (reacts to notes held in its key range): `0` free running, `1` restart on each new note, `2` fade in over `fade-time` seconds, `3` fade out, `4` only while notes are held.
- `min-value` / `max-value` (section "Ranges" below), `parameter`, `cc-number` with `midi-channel`, `pitchbend-enable`, `output-value` (write to a value), `refresh-hz` (updates per second; parameter LFOs use 400), `stop-with-host`, `running-value`, `reset-value`.

**Envelope** writes an ADSR to a parameter, a CC, pitch bend or a value.
- Started by notes in its key range or by a value (`gate-value`).
- `attack`, `decay`, `release` in seconds, `sustain` 0 to 1, `curve` `0` linear / `1` exponential, `one-shot` `0` ADSR / `1` attack-decay only, `retrigger-mode` `0` from where it is / `1` from zero / `2` ignore while busy.
- `min-value` / `max-value`, `parameter`, `cc-number`, `pitchbend-enable`, `output-value`, `refresh-hz`, `stop-with-host`.

**Random wander.** In a Calculator, `random_walk(x)` takes one step of up to `x` (0 to 1) each time it is evaluated and stays between 0 and 1, bouncing off the ends; `random_drift(x)` is similar. To step it on each note, feed `a` from a value trigger and set `only-input-a-hot="1"` (the trigger version of Parameter Random Walk does this). LFO waveform `6` gives a continuous wander at the LFO's rate.

**Ranges.** With neither `min-value` nor `max-value` set, an LFO, Envelope or Generator covers its target's whole range. With them set, they are in the target's own units (CC 0 to 127, the parameter's real range). Panel knobs such as Start and Depth run 0 to 1, and Calculators turn them into real units using the range the parameter chooser publishes (`destination-min` / `destination-max`, section 10). The factory pattern for a parameter LFO with Start, Amount and Bi-directional:
- `Bidir Amt = a*b*0.5` (Bi-directional switch, Amount)
- `Max Norm = a+c*(b-d)` (Start, Amount, `panel:enable`, Bidir Amt)
- `Min Norm = a-c*b` (Start, Bidir Amt, `panel:enable`)
- `Max = a*b+(1-a)*c` and `Min = a*b+(1-a)*c` (Max Norm or Min Norm, parameter max, parameter min), written to the LFO's `max-value` and `min-value`.

When the Strip is off, both ends collapse to Start. The Parameter LFO and Parameter Randomize panels in `examples/panels/Modulation/Parameter/` show it complete (the trigger version of Parameter Random Walk is in `examples/triggers/Modulation/Parameter/`).

**Speed menus.** Synced rate menus map a menu index to cycles per bar with a Calculator, for example `select(d,0.25,0.3333333,0.5,1,2,3,4,6,8,12,16,24,32,0.03125,0.0625,0.125,48,64,...)`. Copy the Speed Map Calculator and its menu from the Parameter LFO or CC LFO example rather than writing a new table.

## 10. Choosing a parameter

A panel that modulates "any parameter" has a parameter row:
- a `Text` label `PARAM`;
- a `PropertyChooser` (the menu of parameters, `id="Parameter Menu"`) with `destination-uid` naming the engine it sets, `destination-property` (`parameter` for a Generator or LFO), and `destination-max` and `destination-min`, which publish the chosen parameter's range as values the Calculators read;
- a `ParamPropDragAndDrop` handle to the left of the chooser, with the same `destination-uid`, `destination-property` and range values. The player drags it onto any knob of the plugin to choose that parameter.

Copy the row exactly from a Parameter panel in the examples and change only the uids. A PropertyChooser has no `parameter`: it is never a macro. Leave the engine's `parameter` empty and the drag handle's `parameter="None"` so the player picks; to start on a parameter, put its id in both (the Note To Parameter trigger example starts on `t1_pitch`). Each plugin's parameter ids are in `toybox-parameters.md`.

## 11. Controls, macros and presets

**PropertyControl**
- `control-type`: `slider` (knob), `menu`, `button`, `carousel` (a menu with arrows, for short ordered lists).
- `target-value` is the value engines read. `property-variable` holds the current value and matches `default`.
- `definitions="Long--Short [value] | ..."` for menus (and buttons: `Off [1] | On [0]`). A plain entry (`8 | 16`) is its own value.
- One control per value; never add a second control just to show a value.
- Copy standard CC, channel and note menus from an existing panel. Note names: `C1 [36]`, C3 is 60.

**Macro or not.** A control with `parameter="macro_knob_N"` (or `macro_select_N`, `macro_button_N`; 32 of each) is a plugin parameter: it is saved in snapshots and the host can automate it. The plugin gives each one a free macro when the panel is added, so in the file number each kind from 1 (`macro_knob_1`, `macro_knob_2`, `macro_select_1`...), in row order: first column top to bottom, then the next column. A control without `parameter` keeps its own value (sticky).
- Use a macro for musical content: shape, depth, rate, timing, envelope times and levels, Scale.
- Keep utilitarian settings sticky: Key, CC numbers, channels, routing, curves, thresholds, smoothing, note and velocity ranges, and mode switches that change what other controls mean (Sync, Thru, One Shot).
- Nothing on a panel that randomises or morphs snapshots is a macro.
- A macro-bound knob always runs 0 to 1: scale it with a Calculator.

**Panel presets** (the small preset menu on a panel):
- The first participating control in the file carries `presets="Name[value],Name2[value2],..."`; every other participating control carries the bare values in the same order: `presets="value,value2,..."`.
- Every participating control has the same number of entries. No commas or `&` in names.
- Menu values are the exact strings from that control's `definitions`.
- Cover every control that is part of the sound; performance knobs that shouldn't jump on recall get no `presets`.

## 12. Layout

- At most 3 rows per column. Row wrappers are Views with ids `Menu Item`, `Knob-Item`, `Toggle-Item` (a tickbox, `control-type="button"`), `Parameter Menu Item` or `Blank` / `Blank-Item` (an empty slot), then a trailing `Spacer` (`flex-grow="0.15"`).
- Two controls sharing one row (a free Rate knob and a synced Rate menu, say): put them in a `<View display="tabbed" tab-height="0" tab-selected="panel:Sync_val_...">` inside the row, one child View per state. The CC Custom LFO and Parameter LFO examples show it.
- Panel widths: 1 column 200, 2 columns 340, 3 columns 480, 4 columns 620, with `min-width` and `max-width` both set to it. Multi-column panels wrap the columns in a row View (`id="2 Columns"` etc.): copy that wrapper from a factory panel with the same number of columns, such as Bar Position To CC. Some larger factory panels have a size menu (Basic / Advanced / Expert) that changes `max-width`; don't copy their width values for a fixed panel.
- Title row: `<View id="Label" ...>` with a centred `Text`, `font="NunitoBlack_ttf" pos-x="7%" pos-width="86%" pos-height="16"`, text in capitals.
- Row label `Text`: `pos-x="2.65957%" pos-y="33.3333%" pos-width="53.7234%" pos-height="16" justification="centred-right" font="NunitoBold_ttf" opacity="0.55"`.
- Menu control: `pos-x="57.4468%" pos-y="33.3333%" pos-width="39.8936%" pos-height="16" lookAndFeel="PopupMenuLookAndFeel"`.
- Knob control: `filmstrip="Blank_IconKnobV3_2_png" num-filmstrip-images="128" slider-textbox="no-textbox" slider-type="rotary-horizontal-vertical"` (bipolar knobs `Blank_IconKnobV3_2_bi_png`); copy its exact position values from an example panel.
- Background: `<Rectangle id="Background" corner-radius="6" fill-gradient="linear-gradient(0,0% ffXXXXXX,64% ffYYYYYY,100% ffYYYYYY)"/>`, colours shared within a family of panels.

## 13. Tooltips

- On the panel root View: `Panel Name: what it does`.
- On every control, and the same on its row label: `Label: what it does`. Mode switches say what both states do.
- On a trigger: `Notes in this range <do something>`.
- Plain, concise sentences for musicians, British spelling, ASCII only, no full stop at the end.

## 14. Strip presets

A **Strip Preset** saves the whole Strip (several panels) in one file, loaded from the small menu above the left end of the Strip. The file goes in `~/Library/Application Support/Toybox/<Plugin>/Strip Presets/` as `<Name>.preset`:

```xml
<?xml version="1.0" encoding="UTF-8"?>

<gui-patch selective-load="1">
  <guiNodes>
    <guiNode nodeID="Utility Strip" fast-load="1">
      <nodeXML>
        <View id="Utility Strip" scroll-mode="scroll-horizontal" lookAndFeel="CustomLookAndFeel" opacity-value="panel:enable" opacity="0.5">
          ...the panels, one after another, each as in its own file...
        </View>
      </nodeXML>
    </guiNode>
  </guiNodes>
</gui-patch>
```

Every trigger in a strip preset has its own unique `miditrigger-uid`. `examples/strip-presets/` holds the factory ones.

## 15. Older conventions in the example panels

The factory panels in `examples/` were written over several versions. They all load and work, but write new panels the way this guide says. What you'll see in the examples, and what to write instead:

- Value names with a hyphen before the stamp (`panel:Vel_val-836557823347`): write underscores (`panel:Vel_val_850442639216`).
- `<_multiCopy>` around a single View: a bare View root is enough (either works).
- `Routing_<stamp>` cables: fine; `cable_<stamp>` is the current name.
- Engines after the GUI nodes: order doesn't matter, engines first is easier to read.
- `position` numbers above 2, or gaps: the Strip renumbers them; write 0, 1, 2.
- `input-e-value` on a Calculator: there is no fifth input; it reads 0.
- `select-enabled-value="sequence:midi_playback"` on triggers: use `panel:enable` so the panel works in every plugin.
- Panel widths that differ from 200 / 340 / 480 / 620, or a size menu: fixed panels use those four widths.
- A few files with LF line endings: use CRLF.
- Tooltips ending in a full stop: no full stop.

## 16. Checklist

1. The file parses, is UTF-8 without a byte order mark, plain ASCII, CRLF with a trailing line break.
2. One bare root View, or `<_multiCopy>` only when there is more than one top-level node; every top-level node has the panel's id; no engine nodes outside the View.
3. Every stamp is unique in the file and ends the name; new value names use underscores, no hyphens.
4. Panel values reach Calculators only through `input-a-value` ... `input-d-value`; every value that is read is written somewhere, and every `destination-uid` names a node in the panel.
5. MIDI engines: positions from 0 with no gaps, one band, each gated by `panel:enable` (directly or through a Calculator).
6. No column has more than 3 rows; the panel width matches its column count.
7. Macros numbered from 1 in row order; preset lists have equal lengths on every participating control.
8. Trigger panels: one placement trigger, label up to 9 characters, note ranges agree between the trigger and the engine.
9. Every control and the panel have tooltips.
10. `tools/check_panel.py` reports no errors.

## 17. Complete example: Fixed Velocity

The factory panel `examples/panels/Utilities/Miscellaneous/Fixed Velocity.xml`: one Mapper that sets every note's velocity, driven by a macro menu. (It predates the underscore rule, so its value name has a hyphen.)

```xml
<?xml version="1.0" encoding="UTF-8"?>

<View tooltip="Fixed Velocity: Forces every note to a single fixed velocity" padding="6" display="contents" max-width="200" min-width="200"
      id="Fixed Velocity" canvas-viewport="1" hide-canvas-header="1" max-height="160">
  <Mapper mapper-uid="Mapper_836557823346" position="0" process-band="after_triggers"
          id="Velocity Mapper" input-low-note="0" input-high-note="127"
          delay-input-for-settle="0" delay="0" sync-to-host="0" consume-mode="1"
          note-velocity="panel:Vel_val-836557823347" enabled="panel:enable"/>
  <Rectangle fill-gradient="linear-gradient(0,0% ff42736e,64% ff457873,100% ff457873)"
             corner-radius="6" id="Background"/>
  <View id="Panel" margin="0" padding="0" border="0" background-color="00000000"
        flex-direction="column">
    <View margin="0" padding="0" border="0" display="contents" id="Label"
          background-color="00000000" flex-grow="1">
      <Text id="Label" text="FIXED VELOCITY" stretch="1" margin="0" padding="0"
            border="0" background-color="00000000" pos-x="7%" pos-width="86%"
            pos-height="16" lookAndFeel="CustomLookAndFeel" justification="centred"
            font="NunitoBlack_ttf" pos-y="31.9149%" opacity="1"/>
    </View>
    <View margin="0" padding="0" border="0" display="contents" id="Menu Item"
          border-color="" background-color="00000000">
      <Text id="Label" text="VELOCITY" stretch="1" margin="0" padding="0"
            border="0" background-color="00000000" pos-x="2.65957%" pos-y="33.3333%"
            pos-width="53.7234%" pos-height="16" lookAndFeel="CustomLookAndFeel"
            justification="centred-right" font="NunitoBold_ttf" opacity="0.55"
            tooltip="Velocity: Sets the output velocity for every note. As Played = keep the velocity you played."/>
      <PropertyControl pos-x="57.4468%" pos-y="33.3333%" pos-width="39.8936%" pos-height="16"
                       control-type="menu" default="127" lookAndFeel="PopupMenuLookAndFeel"
                       id="Velocity--Velocity" definitions="As Played--Played [0] | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 | 88 | 96 | 104 | 112 | 120 | 127"
                       property-variable="0" parameter="macro_select_1" target-value="panel:Vel_val-836557823347"
                       tooltip="Velocity: Sets the output velocity for every note. As Played = keep the velocity you played."/>
    </View>
    <View margin="0" padding="0" border="0" display="contents" id="Blank"
          border-color="" background-color="00000000"/>
    <View margin="0" padding="0" border="0" display="contents" id="Blank"
          border-color="" background-color="00000000"/>
    <View margin="0" padding="0" border="0" display="contents" id="Spacer"
          border-color="" background-color="00000000" flex-grow="0.15"
          pos-x="0.403226%" pos-y="85.1351%" pos-width="100%" pos-height="14.8649%"/>
    <OutputPort name="Velocity" value="panel:Vel_val-836557823347"/>
  </View>
</View>
```

<!-- END OF TOYBOX-PANELS -->
