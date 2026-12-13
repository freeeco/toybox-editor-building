# Toybox Panel Building Reference

How to build **panels** for the Utility Strip, the row of small modules along the bottom of every Toybox Audio plugin (Thump One, Buzz Zone, Mega Tune and the rest). A panel is a compact unit with its own controls: an LFO or envelope that moves a plugin control, a MIDI note effect (transpose, arpeggiator, humanize), a CC mapper, a snapshot selector. The same panel file works in every Toybox plugin.

This file is separate from `toybox-building.md`, which covers patches in the Editor (audio modules and cables). Panels are built from a different set of parts: GUI controls plus MIDI and modulation engines (Calculator, Generator, LFO, Envelope, Mapper and so on) that run inside the plugin's MIDI and parameter system.

## For AI assistants: read this first

- **Read the whole file before writing anything.** Its last line is `<!-- END OF TOYBOX-PANELS -->`. If you can't see that line, your tool cut the file short: ask the user to download `toybox-panels.md` and attach it to the chat.
- **What to deliver.** One complete panel file, `<Panel Name>.xml`, written out in full with no `...` placeholders. If you can create downloadable files, deliver it as a file; otherwise give it as a single `xml` code block and tell the user to save it with that exact name.
- **Build by adapting.** `examples/panels/` in the repository is the plugins' own panel library, 138 panels in folders. Start from the closest one and copy its structure, layout values and definitions strings exactly; change only what the new panel needs. Every rule below is visible in those files.
- **How the user loads it.** Put the file in the plugin's Panels folder, in a folder of their choice: `~/Library/Application Support/Toybox/<Plugin>/Panels/` on macOS, `%LOCALAPPDATA%\Toybox\<Plugin>\Panels\` on Windows (`<Plugin>` is the plugin's name, for example `Thump One`). Then click an empty part of the Utility Strip and choose **Add Panel**: the menu lists every panel in that folder, with each subfolder as a submenu. A panel file in that folder can also be dragged straight onto the Strip.
- Run the Checklist (section 15) before answering.

---

## 1. What a panel is

A panel file is one XML snippet. Its root is a `<View>` holding three kinds of child:

1. **Engine nodes** that do the work: `Calculator`, `Generator`, `LFO`, `Envelope`, `Mapper`, `Mseg`, `Arpeggiator`, `Evaluate`. They read and write **values** (named properties such as `panel:Rate_val_839670160478`), MIDI, and plugin parameters.
2. **GUI nodes** the player sees: the background `Rectangle`, rows of `Text` labels and `PropertyControl` knobs and menus, choosers for picking a parameter.
3. Optionally `OutputPort` / `InputPort` lines that show a value as a port when the panel is viewed in the Editor canvas.

The engines listed first, then the GUI. Controls write values; engines read them. Panels have no audio cables: everything travels as values, MIDI and parameter changes.

## 2. File format

- UTF-8 with no byte order mark. First line `<?xml version="1.0" encoding="UTF-8"?>`, then one blank line, then the root.
- CRLF line endings with a trailing CRLF.
- Plain ASCII only: a plain hyphen `-`, never typographic dashes or minus signs.
- In attribute values, escape `&` as `&amp;` and `<` as `&lt;`. Nothing else needs escaping.
- The file must parse as XML.

## 3. Structure and ids

- **One top-level node**: ship the panel `<View>` bare, as the root. **More than one** top-level node (a panel plus its keyboard trigger, section 7): wrap them in `<_multiCopy>` ... `</_multiCopy>`.
- **Every top-level node shares the same `id`: the panel's name** (`id="Fixed Velocity"`). That is how a panel's parts are kept together for deleting and saving. Nested nodes get their own distinct, descriptive ids.
- Engine nodes are children of the panel View, before the GUI nodes. An engine node outside the View is malformed.
- Panel root View attributes: `padding="6" display="contents"`, `min-width` and `max-width` both set to the panel width (section 12), plus `canvas-viewport="1" hide-canvas-header="1" max-height="160"` so the panel shows live in the Editor canvas.
- Don't end an id in a space and a number in brackets (`" (2)"`): that shape is read as a duplicate counter. An id ending in `[global]` marks a panel that may only exist once.

**Control ids** (`PropertyControl`, choosers): `Long Name--Short Name`, the short half up to about 10 characters, for example `Octave Mode--Oct Mode`, `Start--Start`. Every control gets its own id. Title Case, no `Knob` / `Menu` suffix. Layout views keep their standard ids (`Controls`, `Spacer`, `Label`, `Menu Item`, `Knob-Item`, `Blank`).

## 4. Names, unique stamps and values

- **Attribute names** are lower case with hyphens: `control-type`, `input-low-note`.
- **Value names** use underscores and no hyphens, because expressions read `-` as minus: `panel:Rate_val_839670160478`. (Some older factory panels have hyphens in value names; they work when only referenced through attributes, but write new ones with underscores.)
- Value families inside a panel: `panel:Name_val_<stamp>` (a control's value), `panel:Name_out_<stamp>` (a Calculator output), `panel:Name_state_<stamp>` (a chooser's raw state), `panel:Name_index_<stamp>` (a menu index).
- **Node identities**: `Calculator_<stamp>`, `Gen_<stamp>`, `Map_<stamp>`, `view_<stamp>`, `cable_<stamp>`, `MidiTrigger_<stamp>`, `Mapper_<stamp>`.
- A **stamp** is a run of at least 5 digits at the very end of the name, normally milliseconds since 2000-01-01 UTC (12 digits). Give every node and value its own, counting up by 1 from one starting number. The plugin re-stamps them when a panel is added, so clashes with other panels don't matter; references inside one panel are re-stamped together and stay connected.
- **Value names inside a Calculator `expression` are not re-stamped.** A panel's own values must reach a Calculator through its `input-a-value` ... `input-d-value` attributes and appear in the expression as `a` ... `d`. Only fixed global names such as `system:...` may be written inside an expression.
- Global values a panel can read: `sequence:midi_playback` (1 while the plugin's MIDI processing is on), `playhead:timeInBars`, `playhead:bpm`, `panel:enable`, `system:snapshot_morph_time_ms` and others seen in the examples.

## 5. Processing order: bands and position

MIDI-processing engines run in an order set by two attributes:

- `process-band`: `before_triggers` (before the keyboard triggers read the MIDI), `after_triggers` (the default, right for almost everything, CC output included) or `after_sequencers` (after the plugin's sequencers, for panels that must see their notes).
- `position`: order inside the band, counting from 0 within the panel, lower first. A panel with one MIDI engine uses `position="0"`; with three, `0`, `1`, `2` with no gaps. Keep all of a panel's MIDI engines in the same band. The Strip renumbers positions from the panel order when a panel is added, so these only set the order inside the panel.
- A message-thread Calculator (no `enable-midi`) takes no position or band. MidiTriggers have no band.
- Gate every MIDI engine with `enabled="sequence:midi_playback"`, so the plugin's global MIDI switch turns it off.
- An engine that feeds another through a cable (section 6) sits at a lower position in the same band.

## 6. Cables between engines

- `input-buffer-uid` / `output-buffer-uid` choose which MIDI stream an engine reads and writes. Empty is the main stream. Internal cables are named `cable_<stamp>`.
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
- `select-enabled-value="sequence:midi_playback"`. `midi-channel-value="0"` is any channel.
- `select-type-value`: `0` parameter (writes the parameter in its own units: bind `select-start-value` and `select-max-value` to the chooser's published min and max), `1` snapshot, `2` value (each key writes its index to `select-value-id`; map indexes with a `select(a, v0, v1, ...)` Calculator), `3` sequence step.
- Always write `select-start-value` and `select-max-value`: an explicit `select-max-value="0"` means a literal zero.

## 8. Calculator

The Calculator evaluates an expression on up to four inputs and publishes the result.

**Inputs and evaluation**
- Four inputs only: `a` to `d`, from `input-a-value` ... `input-d-value`. A fifth input reads 0; split the work across Calculators.
- Inputs take value names, not bare numbers (write numbers in the expression itself).
- A message-thread Calculator evaluates when the panel loads and whenever an input changes. `only-input-a-hot="1"` re-evaluates on `a` only; `input-a-bangs="1"` treats `a` as a trigger; `dont-init="1"` skips the first evaluation.
- An input bound to `playhead:timeInBars` makes the Calculator tick with the song.
- Scale knob ranges with a Calculator (`expression="a*0.05"`), not by giving a knob an odd range.

**MIDI mode** (`enable-midi="1"`)
- `midi-filter`: a comma list of `note` (default), `cc`, `pitchbend`, `aftertouch`, `polyphonic-aftertouch`. Other events pass through untouched.
- `destination`: `note`, `vel` or `channel`. To write a CC value or a pitch bend, write `vel`.
- `consume-mode`: `0` merge (notes only), `1` replace matching events (default), `2` block everything matched, `3` tap (everything passes; the expression only drives the outputs).
- Returning `dont_output` drops the event. A velocity of 0 or less, a note below 0 or a channel below 1 drops a note; a CC, bend or aftertouch value of 0 is valid.
- Reading a CC without changing it: tap mode with `select(equal_to(cc_number, a), dont_output, cc_value)`.
- Dynamic values must arrive through `a` to `d`.
- A MIDI-mode Calculator doesn't write a plugin parameter: publish to a value and let a Generator write the parameter.
- Velocity floor: `select(greater_than(vel,0), dont_output, vel)` guards against note-on velocity 0.

**Expression language**
- Functions: `abs and clip clip_max clip_min cos count degrees_to_radians equal_to exp2 greater_than greater_than_or_equal less_than less_than_or_equal lin_interp log2 max min mix modulo not not_equal_to or radians_to_degrees random_drift random_integer random_walk round round_down round_up scale select sin square_root tan wrap`.
- Symbols: `a b c d random pi previous_a previous_b previous_c previous_d previous_output system_time transport_bars transport_seconds transport_playing bpm dont_output shift_is_down control_is_down`, and in MIDI mode `note`, `vel`, `channel`, `cc_number`, `cc_value`, `pitchbend` (0 to 16383), `at_number`, `at_pressure`.
- There is no `pow`: use `exp2(n*x)`.
- `select(i, v0, v1, ...)` picks by index, so the second argument is the value for 0. As a condition: `select(equal_to(x,y), <if false>, <if true>)`.
- `modulo()` is for whole numbers; use `wrap()` for continuous values. Bar phase: `wrap(a,b)/b` with `a` = `playhead:timeInBars`.
- `scale(in, inMin, inMax, outMin, outMax)`; guard equal bounds with `scale(a,b,c+equal_to(b,c),0,1)`.
- An unknown symbol silently reads 0, so check every name.

## 9. Engines

**Generator** writes a parameter, a CC or notes from a value.
- `note-mode`: `0` off (CC or parameter), `1` gate, `2` steps, `3`/`4`/`5` up / down / up-down, `6` contour, `7` euclidean.
- Smoothing: `smooth-mode` `0` off, `1` linear, `2` exponential, with `smooth-ms` (or `smooth-up-ms` / `smooth-down-ms`). Use it for anything time-based.
- CC output: `cc-number`, `midi-channel`, min and max in CC units. Pitch bend: `pitchbend-enable="1" min-value="0" max-value="16383"`.

**LFO, Envelope, Generator ranges.** With neither `min-value` nor `max-value` set, the output is 0 to 1 over the target's range. With either set, they are in the parameter's own units. Panel knobs such as Start and Amount are 0 to 1, and Calculators turn them into real units using the chooser's published maximum. The standard pattern for an LFO with Start, Amount and Bi-directional knobs:
- `Bidir Amt = a*b`
- `Max = clip(a+c*b,0,1)*d` (Start, Amount, `sequence:midi_playback`, parameter max)
- `Min = clip(a-c*b,0,1)*d` (Start, Bidir Amt, `sequence:midi_playback`, parameter max)

The Parameter LFO, Envelope and Random Walk panels in `examples/panels/Modulation/Parameter/` show it complete.

**Mapper** snaps, delays or reshapes notes. Snapping: `consume-mode="1"` with `snap-to-scale="1"`. Set `delay-input-for-settle="0"` unless a trigger feeds the Mapper through a value.

## 10. Choosing a parameter

A panel that modulates "any parameter" has a parameter row:
- a `Text` label `PARAM`;
- a `PropertyChooser` (the menu of parameters) with `destination-uid` naming the engine it sets, `destination-property` (`parameter` for a Generator or LFO), and `destination-max` (plus `destination-min` for trigger panels), which publishes the chosen parameter's range as values the Calculators read;
- a `ParamPropDragAndDrop` handle to the left of the chooser, with the same `destination-uid`, `destination-property` and range values. The player drags it onto any knob of the plugin to choose that parameter.

Copy the row exactly from a Parameter panel in the examples and change only the uids. A PropertyChooser has no `parameter`: it is never a macro.

## 11. Controls, macros and presets

**PropertyControl**
- `control-type`: `slider` (knob), `menu`, `button`, `carousel` (a menu with arrows, for short ordered lists).
- `target-value` is the value engines read. `property-variable` holds the current value and matches `default`.
- `definitions="Long--Short [value] | ..."` for menus (and buttons: `Off [1] | On [0]`). A plain entry (`8 | 16`) is its own value.
- One control per value; never add a second control just to show a value.
- Copy standard CC, channel and note menus from an existing panel. Note names: `C1 [36]`, C3 is 60.

**Macro or not.** A control with `parameter="macro_knob_N"` (or `macro_select_N`, `macro_button_N`; 32 of each) is a plugin parameter: it is saved in snapshots and the host can automate it. The plugin gives each one a free macro when the panel is added, so number them from 1 in the file, in row order. A control without `parameter` keeps its own value (sticky).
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

- At most 3 rows per column. Row wrappers are Views with ids `Menu Item`, `Knob-Item`, `Parameter Menu Item` or `Blank` (an empty slot), then a trailing `Spacer` (`flex-grow="0.15"`).
- Panel widths: 1 column 200, 2 columns 340, 3 columns 480, 4 columns 620. Multi-column panels wrap the columns in `<View id="N Columns" min-width="W" max-width="W">` with spacer columns either side.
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

## 15. Checklist

1. The file parses, is UTF-8 without a byte order mark, plain ASCII, CRLF with a trailing line break.
2. One bare root View, or `<_multiCopy>` only when there is more than one top-level node; every top-level node has the panel's id; no engine nodes outside the View.
3. Every stamp is unique in the file and ends the name; new value names use underscores, no hyphens.
4. Panel values reach Calculators only through `input-a-value` ... `input-d-value`; every value that is read is written somewhere, and every `destination-uid` names a node in the panel.
5. MIDI engines: positions from 0 with no gaps, one band, each gated by `enabled="sequence:midi_playback"`.
6. No column has more than 3 rows; the panel width matches its column count.
7. Macros numbered from 1 in row order; preset lists have equal lengths on every participating control.
8. Trigger panels: one placement trigger, label up to 9 characters, note ranges agree between the trigger and the engine.
9. Every control and the panel have tooltips.

## 16. Complete example: Fixed Velocity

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
