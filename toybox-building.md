# Toybox Editor Building Reference

How to build patches for the Toybox Editor, the modular patcher built into every Toybox Audio plugin. Section A covers every plugin. Each plugin then has its own section with its module collection and its preset format. The first plugin covered is **Mega Tune**, whose patches are called Modes.

## For AI assistants: read this first

- **Read the whole file before writing anything.** It is about 22,000 words long and its last line is `<!-- END OF TOYBOX-BUILDING -->`. If you can't see that line, your tool cut the file short. Don't guess module or port names: ask the user to download this file and attach it to the chat. Download it from https://github.com/freeeco/toybox-editor-building (the green Code button, then Download ZIP), or open the raw file and save it.
- **What to deliver.** One complete Mode file as a single `xml` code block. Write it out in full from the first line to `</template>`, with no `...` and no "unchanged" placeholders. Name it in a line above the block, for example `Barber Shop.mode`.
- **How the user loads it.** Copy the XML, then in Mega Tune choose Manage Modes > Paste Mode from the Mode menu. They can then save it with Manage Modes > Save Mode As. Or they can save the text as `<Name>.mode` in the Modes folder: `~/Library/Application Support/Toybox/Mega Tune/Modes` on macOS, `%LOCALAPPDATA%\Toybox\Mega Tune\Modes` on Windows.
- **Build by adapting, not inventing.** Start from the Base Graph (B.3) and the Panels (B.5), add your modules using the Recipes (B.6), and use only module types and port ids listed in B.8. The `examples/` folder of the repository holds every factory Mode; the closest one is usually the best starting point.
- **Before answering, run the Checklist (B.7)** against your file. If you can run Python, also check it with `tools/check_mode.py` from the repository (it needs `tools/ports.json` beside it): `python3 check_mode.py "Barber Shop.mode"`.
- If the user pastes back an error or says it doesn't sound right, check the file against the Checklist and the Recipes again, and fix the cause rather than the symptom.

---

# Section A: Patches in the Toybox Editor (all plugins)

## A.1 How a patch is stored

A patch is XML. It lives inside a `View` element, and every child element of that View is one node on the Editor canvas. The element name is the node's type:

- **Modules** from the plugin's audio collection, for example `<mono_psolashifter .../>`. Their type names and port ids are listed in the plugin's module reference.
- **Controls** that bring a plugin parameter into the patch: `<PropertyControl .../>` (A.5).
- **Notes** on the canvas: `<Comment .../>` and `<Arrow .../>` (A.6).

The order of the elements doesn't change the sound.

## A.2 Ports and connections

Each port is an attribute, named by its port id. Its value says what is on the port:

| Value | Meaning |
|---|---|
| `440`, `0.5`, `-12` | A fixed number. Write digits, `.` and `-` only, never exponent form such as `1e-3`. |
| `Sync`, `YIN` | One of the port's named choices (where the reference lists `choices=`). Writing the index number also works. |
| `Audio_<stem>_<stamp>` | An audio connection (a **net**). Every port holding the same net name is connected. |
| `<Id>:target_value_<stamp>` | A **value name**, carrying a control's value (A.5). |
| (attribute left out) | Unwired. The port reads its default from the module reference, or 0 if none is listed. |

**Net names.** A net name must:
- start with `Audio_`;
- contain no colon and no spaces;
- end in a run of at least 5 digits (the stamp).

`Audio_849298857443` and `Audio_Tenor_850600000012` are both valid; `Audio_Tenor` is not, because it has no digits at the end and the Editor reads it as plain text. Stamps are normally milliseconds since 2000-01-01 UTC (12 digits in 2026). Any unique 12-digit number works; an easy rule is to pick one starting number and count up by 1 for each new name. A readable stem (`Audio_TenorShift_850600000012`) makes a big patch easier to follow and is kept when the user copies and pastes nodes in the Editor.

**Wiring rules:**
- An output port gets a new net name. Inputs that should hear it repeat the same name. One output can feed any number of inputs.
- A net has exactly **one** driving output. To add signals together use Add (`mono_add`) or Mixer (`mono_mixer`).
- Every net must be both driven (by an output) and read (by at least one input). Leave an unused output's attribute out altogether.
- Signals run sample by sample, so a feedback loop is allowed; it adds one sample of delay.
- Input ports marked `<audio>` only accept a net. Ports marked `<audioValue>` accept a net, a fixed number or a value name.
- Ports marked hidden in the reference work like any other: just write the attribute.

## A.3 Node layout: `node-data`

Every node has `node-data="x=...,y=..."`, its top-left position on the canvas in pixels, on multiples of 4. Add `,minimise=1` for the types the reference marks `(minimised)`. Layout only affects how the patch looks in the Editor, never the sound, but keep boxes from piling on top of each other. A minimised box is 80 px wide and about 50 px tall. A full box is 180 px wide (oscillators about 260) and about 24 px plus 20 px for each port it shows tall, so a Pitch Quantizer or PSOLA Shifter is around 200 px. A grid of 128 px across and 96 px down works for minimised boxes; for full boxes leave 240 px across and their height plus 24 px down. The factory Modes put the Mode's own PropertyControls in a column at x=36 from y=1240, 100 px apart, and its modules in columns to the right of them, below the base graph. `display-colour="<Colour>"` tints a node (Red, Orange, Amber, Yellow, Lime, Green, Mint, Aqua, Cyan, Sky, Blue, Indigo, Violet, Purple, Magenta, Pink). Give every node you add to a Mode the same colour, so the Mode's own part stands out from the base graph.

## A.4 Signal conventions

- Audio runs -1 to 1. Most control signals run 0 to 1 or -1 to 1.
- **Pitch** comes in three forms; check each port's description for which one it wants:
  - a note number with fractions, 60 is middle C (the Pitch Quantizer);
  - 0 to 1 at 0.1 per octave, which is the note number divided by 120 (MIDI In, Pitch To Freq);
  - Hz (Pitch Detector output, oscillator and filter frequencies).
- **Pitch shifts** are in cents: 100 is one semitone, 1200 one octave.
- **Times** are in seconds unless a port says ms.
- **Gates and triggers** fire as they rise past 0.
- Crossfade-style controls: `mono_xfade` gives A at `pos` 0 and B at `pos` 1.

## A.5 Bringing a plugin parameter in: PropertyControl

A `PropertyControl` node reads a plugin parameter and puts its value on a value name. The patch reads that value name wherever it is needed:

```xml
<PropertyControl node-data="x=36,y=1340,minimise=1" id="Blend" display-colour="Lime"
                 visible="0" parameter="macro_blend" control-type="slider"
                 default="50" property-variable="50" target-value="Blend:target_value_850434847095"
                 pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
<mono_mult node-data="x=264,y=1240,minimise=1" in-a="Blend:target_value_850434847095" in-b="0.01" out="Audio_850434847096"/>
```

- `id` is the node's title. The value name is `<id with spaces as _>:target_value_<stamp>`, and it must be unique in the file.
- `parameter` is the plugin parameter id. The value on `target-value` is the parameter's real value, in its own units (Blend above is 0 to 100).
- `default` and `property-variable` are both the value the parameter is set to when the patch loads.
- `control-type` is `slider` for a knob, `menu` for a list (then also `definitions="NAME A [0] | NAME B [1] | ..."`, and the value is the index), or `button` for an on/off switch (0 or 1).
- Keep `visible="0"` and the four `pos-` attributes as shown.
- Some base-graph PropertyControls carry `dont-init-parameter="1"`: they read a main plugin knob without resetting it when the patch loads. Leave those as they are, and don't add the attribute to a Mode's own controls, so each Mode knob starts at its `default`.
- Every value name a module reads must have its PropertyControl in the same patch.

## A.6 Notes on the canvas

```xml
<Comment node-data="x=36,y=1150,w=900" text="Barber Shop: four voices in close harmony" display-colour="Lime"/>
<Arrow node-data="x=216,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
```

Comments are plain sentences with no full stop at the end, in plain ASCII. Escape `&` as `&amp;` and `<` as `&lt;` inside any attribute.

---

# Section B: Mega Tune

## B.1 What a Mode is

Mega Tune is a pitch corrector whose whole sound is an Editor patch. A **Mode** is a file that replaces three parts of the plugin at once:

1. the patch (the **Editor Container**);
2. the two Effect knobs and their labels (**Effect Controls**);
3. the three Tweak knobs (**Tweak Controls**).

The main controls (Depth, Speed, Humanize, Flex, Detune), the key, scale and keyboard settings are not part of a Mode; the base graph reads them.

## B.2 File layout

```xml
<?xml version="1.0" encoding="UTF-8"?>

<template selective-load="1">
  ...the 15 PARAM lines from B.3, unchanged...
  <guiNodes>
    <guiNode nodeID="Editor Container" fast-load="1">
      <nodeXML>
        <View id="Editor Container" class="nomargin" display="contents" visible="0">
          ...the base graph nodes from B.3, then your Mode's nodes, then the notes...
        </View>
      </nodeXML>
    </guiNode>
    <guiNode nodeID="Effect Controls" fast-load="1">
      <nodeXML>
        ...the Effect Controls View from B.5, with your labels...
      </nodeXML>
    </guiNode>
    <guiNode nodeID="Tweak Controls" fast-load="1">
      <nodeXML>
        ...the Tweak Controls View from B.5, with your labels...
      </nodeXML>
    </guiNode>
  </guiNodes>
</template>
```

All three guiNodes must be present. The file is plain ASCII.

## B.3 The Base Graph

Every Mode starts with this patch, a complete pitch corrector. Copy it **unchanged**: every node, attribute and net name. It reads the plugin's own knobs through its PropertyControls (ids such as Depth and Speed), so don't add PropertyControls for those parameters again. The only changes a Mode makes to it are the ones listed under "Changing the base graph" below.

The PARAM lines (they set the pitch detector, and go straight after `<template selective-load="1">`):

```xml
  <PARAM id="autotune/gate" value="0.004999999888241291"/>
  <PARAM id="autotune/lockThresh" value="0.8799999952316284"/>
  <PARAM id="autotune/previewSamples" value="32.0"/>
  <PARAM id="autotune/previewThresh" value="0.1000000014901161"/>
  <PARAM id="autotune/hold_ms" value="1.0"/>
  <PARAM id="autotune/hysteresis_cents" value="1.0"/>
  <PARAM id="autotune/min_improve" value="0.0"/>
  <PARAM id="autotune/max_semitones" value="12.0"/>
  <PARAM id="autotune/slide_sensitivity" value="0.0"/>
  <PARAM id="autotune/flex_knee" value="10.0"/>
  <PARAM id="autotune/smooth_select" value="1.0"/>
  <PARAM id="autotune/smooth_deadband" value="2.0"/>
  <PARAM id="autotune/smooth_capture_in" value="110.0"/>
  <PARAM id="autotune/smooth_capture_full" value="25.0"/>
  <PARAM id="autotune/trackSmooth" value="0.97"/>
```

The Editor Container View with the base graph (your nodes go after the `PropertyControl id="Pitch Display"` line and before the first `Comment`):

```xml
        <View id="Editor Container" class="nomargin" display="contents" visible="0">
          <mono_input node-data="x=36,y=56,minimise=1" out-l="Audio_849298857436" out-r="Audio_849298857437"/>
          <mono_add node-data="x=164,y=132,minimise=1" in-a="Audio_849298857436"
                    in-b="Audio_849298857437" out="Audio_849298857438"/>
          <mono_mult node-data="x=164,y=212,minimise=1" in-a="Audio_849298857438"
                     in-b="0.5" out="Audio_849298857439"/>
          <mono_pitchdetect node-data="x=340,y=128" in="Audio_849298857439" freq="Audio_849298857440"
                          gate="Gate:target_value_849298857473"
                          track-smooth="Track_Smoothing:target_value_849298857477" locked="Audio_849298857441"
                          display-colour="Sky"/>
          <mono_freq2pitch node-data="x=568,y=128,minimise=1" in="Audio_849298857440" out="Audio_849298857442"/>
          <mono_mult node-data="x=568,y=200,minimise=1" in-a="Audio_849298857442"
                     in-b="120" out="Audio_849298857443"/>
          <mono_pitchquantizer node-data="x=700,y=128" pitch="Audio_849298857443" correction="Audio_849298857444"
                             locked="Audio_849298857441" target-note="Audio_849298857482"
                             input-note="Audio_849298857481" humanize-mult="Audio_849298857462"
                             display-colour="Lime"/>
          <mono_mult node-data="x=920,y=128,minimise=1" in-a="Audio_849298857444"
                     in-b="Audio_849298857453" out="Audio_849298857445"/>
          <mono_pitchslew node-data="x=1032,y=128" in="Audio_849298857445" retune="Audio_849298857464"
                        out="Audio_849298857446" humanize-amount="Audio_849298857463"
                        smooth-humanize="Smooth_Humanize:target_value_849298857465" curve-mode="Curve_Mode:target_value_849298857466"
                        deadband="Deadband:target_value_849298857467" capture-in="Capture_In:target_value_849298857468"
                        capture-full="Capture_Full:target_value_849298857469" display-colour="Amber"/>
          <mono_add node-data="x=1276,y=128,minimise=1" in-a="Audio_849298857446"
                    in-b="Detune:target_value_849298857470" out="Audio_849298857447"/>
          <mono_circularbuffer node-data="x=1408,y=48" in-l="Audio_849298857436" in-r="Audio_849298857437"
                             cents="Audio_849298857447" period="Audio_849298857448" out-l="Audio_849298857449"
                             out-r="Audio_849298857450" display-colour="Pink"/>
          <mono_out node-data="x=1612,y=48,minimise=1" in-l="Audio_849298857449"
                    in-r="Audio_849298857450"/>
          <mono_period node-data="x=700,y=296,minimise=1" freq="Audio_849298857440"
                     out="Audio_849298857448"/>
          <mono_divide node-data="x=1084,y=392,minimise=1" in-a="Depth:target_value_849298857451"
                       in-b="100" out="Audio_849298857453"/>
          <mono_divide node-data="x=964,y=588,minimise=1" in-a="Speed:target_value_849298857454"
                       in-b="100" out="Audio_849298857456"/>
          <mono_mult node-data="x=1084,y=668,minimise=1" in-a="Audio_849298857456"
                     in-b="Audio_849298857456" out="Audio_849298857459"/>
          <mono_xfade node-data="x=1204,y=668,minimise=1" in-a="Speed_Max:target_value_849298857457"
                      pos="Audio_849298857459" in-b="Speed_Min:target_value_849298857458"
                      out="Audio_849298857460"/>
          <mono_sub node-data="x=1084,y=588,minimise=1" in-a="Audio_849298857462"
                    in-b="1" out="Audio_849298857463"/>
          <mono_xfade node-data="x=1324,y=588,minimise=1" in-a="Audio_849298857460"
                      pos="Audio_849298857463" in-b="Final_Speed:target_value_849298857461"
                      out="Audio_849298857464"/>
          <mono_mult node-data="x=656,y=876,minimise=1" in-a="Bypass:target_value_849298857478"
                     in-b="Audio_849298857441" out="Audio_849298857479"/>
          <mono_mult node-data="x=1308,y=816,minimise=1" in-a="Audio_849298857446"
                     in-b="Audio_849298857479" out="Audio_849298857480"/>
          <mono_xfade node-data="x=1136,y=876,minimise=1" in-a="Audio_849298857481"
                      pos="Pitch_Display:target_value_849298857483" in-b="Audio_849298857482"
                      out="Audio_849298857484"/>
          <mono_mult node-data="x=1308,y=908,minimise=1" in-a="Audio_849298857484"
                     in-b="Audio_849298857479" out="Audio_849298857485"/>
          <mono_tunemeters node-data="x=1468,y=864" correction="Audio_849298857480" note="Audio_849298857485"
                         display-colour="Violet"/>
          <PropertyControl node-data="x=164,y=340,minimise=1" id="Gate" display-colour="Sky"
                           visible="0" parameter="autotune/gate" control-type="slider" default="0.005"
                           property-variable="0.005" target-value="Gate:target_value_849298857473"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=164,y=440,minimise=1" id="Track Smoothing" display-colour="Sky"
                           visible="0" parameter="autotune/trackSmooth" control-type="slider"
                           default="0.97" property-variable="0.97" target-value="Track_Smoothing:target_value_849298857477"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=412,minimise=1" id="Depth" display-colour="Lime" dont-init-parameter="1"
                           visible="0" parameter="autotune/depth" control-type="slider"
                           default="100" property-variable="100" target-value="Depth:target_value_849298857451"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=508,minimise=1" id="Speed" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/speed" control-type="slider"
                           default="50" property-variable="50" target-value="Speed:target_value_849298857454"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=604,minimise=1" id="Speed Max" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/speed_max" control-type="slider"
                           default="430" property-variable="430" target-value="Speed_Max:target_value_849298857457"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=700,minimise=1" id="Speed Min" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/speed_min" control-type="slider"
                           default="20" property-variable="20" target-value="Speed_Min:target_value_849298857458"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1324,y=700,minimise=1" id="Final Speed" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/humanize_final_speed" control-type="slider"
                           default="800" property-variable="800" target-value="Final_Speed:target_value_849298857461"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=260,minimise=1" id="Smooth Humanize" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/smooth_humanize" control-type="slider"
                           default="0" property-variable="0" target-value="Smooth_Humanize:target_value_849298857465"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=356,minimise=1" id="Curve Mode" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_select" control-type="button"
                           default="0" property-variable="0" target-value="Curve_Mode:target_value_849298857466"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=452,minimise=1" id="Deadband" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_deadband" control-type="slider"
                           default="2" property-variable="2" target-value="Deadband:target_value_849298857467"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=548,minimise=1" id="Capture In" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_capture_in" control-type="slider"
                           default="110" property-variable="110" target-value="Capture_In:target_value_849298857468"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=644,minimise=1" id="Capture Full" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_capture_full" control-type="slider"
                           default="25" property-variable="25" target-value="Capture_Full:target_value_849298857469"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1276,y=216,minimise=1" id="Detune" display-colour="Pink" dont-init-parameter="1"
                           visible="0" parameter="autotune/detune" control-type="slider"
                           default="0" property-variable="0" target-value="Detune:target_value_849298857470"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=512,y=856,minimise=1" id="Bypass" display-colour="Violet" dont-init-parameter="1"
                           visible="0" parameter="bypass_autotune" control-type="button"
                           default="1" property-variable="1" target-value="Bypass:target_value_849298857478"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1028,y=896,minimise=1" id="Pitch Display" display-colour="Violet" dont-init-parameter="1"
                           visible="0" parameter="autotune/show_pitch" control-type="button"
                           default="1" property-variable="1" target-value="Pitch_Display:target_value_849298857483"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <Comment node-data="x=124,y=1056,w=360" text="The Pitch Detector finds the pitch of the voice"
                   display-colour="Mint"/>
          <Comment node-data="x=520,y=1056,w=360" text="the Quantizer works out how far it is from the nearest note in the key"
                   display-colour="Mint"/>
          <Comment node-data="x=944,y=1056,w=360" text="Pitch Slew glides the correction at the Speed setting"
                   display-colour="Mint"/>
          <Comment node-data="x=1408,y=1056,w=320" text="The Circular Buffer shifts both channels by that many cents"
                   display-colour="Mint"/>
          <Arrow node-data="x=216,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
          <Arrow node-data="x=612,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
          <Arrow node-data="x=1036,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
          <Arrow node-data="x=1500,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
        </View>
```

### Taps: the nets a Mode reads

| Net | What it carries |
|---|---|
| `Audio_849298857436`, `Audio_849298857437` | The plugin input, left and right (the dry voice) |
| `Audio_849298857439` | The input as mono (left plus right, halved). Feed harmony shifters from this |
| `Audio_849298857440` | The detected pitch in Hz, 0 when nothing is tracked |
| `Audio_849298857441` | **Locked**: 1 while the detector has a pitch, 0 while searching |
| `Audio_849298857443` | The **sung note**, as a note number with fractions (60 is middle C) |
| `Audio_849298857444` | The **correction** in cents, from the sung note to the nearest scale note, before Depth |
| `Audio_849298857447` | The **lead shift** in cents: correction after Depth, Speed and Detune. This is the shift the lead voice gets |
| `Audio_849298857448` | The **period** of the voice in samples. Every Circular Buffer, PSOLA Shifter and Buffer needs it on `period` |
| `Audio_849298857464` | The **retune time** in ms (Speed with Humanize). Wire it to a Pitch Slew's `retune` so a harmony glides like the lead |
| `Audio_849298857482` | The target note, 1 to 12 counting from C (0 when nothing is tracked). Its changes mark new notes |
| `Audio_849298857449`, `Audio_849298857450` | The **tuned lead**: the base Circular Buffer's left and right outputs |

The **lead target note**, the note the lead is being tuned to, is the sung note plus the correction divided by 100. Most harmony recipes start from it.

### Changing the base graph

A Mode may make only these changes:

1. **Replace the output.** The base graph ends in `<mono_out ... in-l="Audio_849298857449" in-r="Audio_849298857450"/>`, which plays the tuned lead. Every `mono_out` in a patch is summed, so a Mode that makes its own output (almost all do) **deletes this base `mono_out` element** and writes its own, for example the Blend mix in B.6.4.
2. **Put the lead on the PSOLA Shifter**, so the lead gets a formant control. Change the base `<mono_circularbuffer` element to `<mono_psolashifter`, keep all its attributes, and add `formant="<cents>"` and `lock="Audio_849298857441"`. Its outputs are still `Audio_849298857449` / `Audio_849298857450`.
3. **Retune the lead differently**: change the `cents` value on the base Circular Buffer, for example to a net of your own that adds vibrato to `Audio_849298857447`.

## B.4 The five Mode controls

A Mode has five controls: **Effect 1** and **Effect 2** (left panel) and **Tweak 1**, **Tweak 2**, **Tweak 3** (right panel). Each slot is bound to a plugin parameter. Each control needs two things: a PropertyControl in the patch (A.5) that brings its value in, and its panel block (B.5) on the GUI. Both name the same parameter.

| Slot | Knob, 0 to 1 | Menu, index 0 up | On/off button, 0 or 1 |
|---|---|---|---|
| Effect 1 | `macro_knob_60` | `macro_select_60` | `macro_button_60` |
| Effect 2 | `macro_knob_61` | `macro_select_61` | `macro_button_61` |
| Tweak 1 | `macro_knob_62` | `macro_select_62` | `macro_button_62` |
| Tweak 2 | `macro_knob_63` | `macro_select_63` | `macro_button_63` |
| Tweak 3 | `macro_knob_64` | `macro_select_64` | `macro_button_64` |

Three knobs have their own parameters in real units, so the knob and the host show proper values. Use them in place of the slot's `macro_knob_6x`, in any slot:

| Parameter | Range | Default | Use for | In the patch |
|---|---|---|---|---|
| `macro_blend` | 0 to 100 % | 50 | every **Blend** knob | multiply by 0.01 |
| `macro_formant` | -24 to 24 semitones | 0 | every **Formant** knob | multiply by 100 for cents |
| `macro_shift` | -24 to 24 semitones | 0 | every **Shift** knob | multiply by 100 for cents |

Conventions the factory Modes follow:
- **Blend** means the tuned lead against the effect, with both at full level in the middle (default 50). It goes on Effect 1, unless the two Effect knobs are a strong pair, in which case it goes on a Tweak slot.
- On/off settings such as Freeze are buttons. Tempo-synced and stepped settings stay knobs where possible (a `macro_knob_6x` scaled and quantised in the patch, with a stepped readout); use a menu when the choices are names (voicings, chords, patterns).
- Each slot is used once. Every slot should be used.
- Labels are one short word in capitals (BLEND, VOICING, FORMANT, SPREAD). If the user names a knob with two words, shorten it to the word that matters ("Baritone Lag" becomes LAG) and use that same word as the tooltip's prefix; the tooltip sentence can say the rest. Menu item names are short capitals (3RD UP, OCT DWN) and must fit a narrow carousel: about 7 characters.
- Tooltips: `"<Label>: <one plain sentence>"`, British spelling, no full stop at the end, for example `"Blend: Fades from the tuned lead to the harmony, both at full in the centre"`.

## B.5 The Panels

These are the two control views with every slot as a knob. Copy them, then for each slot:

- **Knob**: set the Slider's `parameter` and `tooltip`, and the ParameterLabel's `parameter` and `text`. The two `parameter` values are the same. Set the readout (below).
- **Menu** or **button**: replace the slot's `SvgPath ... Dots` and `Slider ... Knob` elements with the carousel or toggle block below, and replace its `ParameterLabel` with the `Text` label shown.
- Set the Effect Type label (the `text="TYPE"` placeholder in the Effect Type View) to one word of up to 8 letters naming the **kind** of effect, for example HARMONY, STACK, VOICES, STUTTER, SYNTH. Most factory harmony Modes simply use HARMONY. Never the Mode's name.
- Leave every other attribute as it is: positions, fonts and colours are the plugin's layout.

```xml
        <View id="Effect Controls" class="nomargin" display="contents">
          <View id="Effect 1" class="nomargin" display="contents" pos-x="30.594%"
                pos-y="23.729%" pos-width="32.069%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Effect 1 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Effect 1 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_60" shadow-enable="1" shadow-colour="FF06050C" glow-radius="9.00%"
                    glow-opacity="0.85" glow-distance="3.00%" glow-angle="0.5" tooltip="Label: One plain sentence saying what the control does"/>
            <ParameterLabel id="Effect 1 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_60"
                            upper-case-label="1" text="LABEL" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
          <View id="Effect 2" class="nomargin" display="contents" pos-x="63.366%"
                pos-y="23.729%" pos-width="32.069%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Effect 2 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Effect 2 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_61" shadow-enable="1" shadow-colour="FF06050C" glow-radius="9.00%"
                    glow-opacity="0.85" glow-distance="3.00%" glow-angle="0.5" tooltip="Label: One plain sentence saying what the control does"/>
            <ParameterLabel id="Effect 2 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_61"
                            upper-case-label="1" text="LABEL" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
          <View id="Effect Type" class="nomargin" display="contents" pos-x="30.947%"
                pos-y="69.153%" pos-width="64.139%" pos-height="13.559%" view-aspect="6.8500">
            <View id="Effect Type Background" class="nomargin" display="contents" pos-x="27.0073%"
                  pos-y="0%" pos-width="52.1898%" pos-height="100%">
              <Rectangle id="Effect Type Pill" pos-x="6.569%" pos-y="7.500%" pos-width="86.861%"
                         pos-height="85.000%" corner-radius="50%" fill="FF242430"/>
            </View>
            <Text id="Effect Type Label" class="nomargin" pos-x="33.2117%" pos-y="25%"
                  pos-width="37.9562%" pos-height="50%" text="TYPE" lookAndFeel="CustomLookAndFeel"
                  justification="centred" stretch="1" font="NunitoExtraBold_ttf"
                  label-text="80FFFFFF"/>
          </View>
        </View>
        <View id="Tweak Controls" class="nomargin" display="contents">
          <View id="Tweak 1" class="nomargin" display="contents" pos-x="3.44%"
                pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Tweak 1 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Tweak 1 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_62" shadow-enable="1" shadow-colour="FF06050C"
                    glow-radius="9.00%" glow-opacity="0.85" glow-distance="3.00%"
                    glow-angle="0.5" tooltip="Label: One plain sentence saying what the control does"/>
            <ParameterLabel id="Tweak 1 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_62"
                            upper-case-label="1" text="LABEL" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
          <View id="Tweak 2" class="nomargin" display="contents" pos-x="28.122%"
                pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Tweak 2 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Tweak 2 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_63" shadow-enable="1" shadow-colour="FF06050C"
                    glow-radius="9.00%" glow-opacity="0.85" glow-distance="3.00%"
                    glow-angle="0.5" tooltip="Label: One plain sentence saying what the control does"/>
            <ParameterLabel id="Tweak 2 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_63"
                            upper-case-label="1" text="LABEL" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
          <View id="Tweak 3" class="nomargin" display="contents" pos-x="52.804%"
                pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Tweak 3 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Tweak 3 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_64" shadow-enable="1" shadow-colour="FF06050C" glow-radius="9.00%"
                    glow-opacity="0.85" glow-distance="3.00%" glow-angle="0.5" tooltip="Label: One plain sentence saying what the control does"/>
            <ParameterLabel id="Tweak 3 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_64"
                            upper-case-label="1" text="LABEL" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
        </View>
```

**Knob readouts.** A knob's ParameterLabel shows its value. Set it with these attributes on the ParameterLabel:
- `macro_blend`: `value-min="0" value-max="100" decimal-places="0" postfix="%"`
- `macro_formant`: `value-min="-24" value-max="24" decimal-places="1" postfix=" st"`
- `macro_shift`: `value-min="-24" value-max="24" decimal-places="0" postfix=" st"`
- a 0 to 1 knob shown as a percentage: `value-min="0" value-max="100" decimal-places="0" postfix="%"`
- a 0 to 1 knob shown in real units: `value-min="<value at 0>" value-max="<value at 1>" decimal-places="<n>" postfix=" ms"` (or `" Hz"`, `" st"`, `" ct"`). Add `value-scale="X^2"` if the patch squares the knob before using it.
- a stepped knob: `value-text="1/16,1/8,1/4,1/2,BAR" value-round="1"`, one label per step from 0 to 1, matching how the patch quantises it.

**Menu (carousel) block**, shown for Effect 2. Use the slot's own name in each `id`, and the same `definitions` as the menu's PropertyControl in the patch:

```xml
<View id="Effect 2" class="nomargin" display="contents" pos-x="63.366%"
      pos-y="23.729%" pos-width="32.069%" pos-height="44.746%" view-aspect="1.0379">
  <View id="Effect 2 Carousel Background" class="nomargin" display="contents">
    <Rectangle id="Effect 2 Carousel Pill" pos-x="2%" pos-y="34.061%" pos-width="96%" pos-height="30%"
               corner-radius="50%" fill="18000000"/>
  </View>
  <PropertyControl id="Effect 2 Carousel" class="nomargin" pos-x="12%" pos-y="40.061%"
                   pos-width="82%" pos-height="18%" label-height="125%"
                   control-type="carousel" parameter="macro_select_61" definitions="3RD UP [0] | 3RD DWN [1] | 4TH UP [2] | 4TH DWN [3] | 5TH UP [4] | 5TH DWN [5] | 6TH UP [6] | 6TH DWN [7] | OCT UP [8] | OCT DWN [9]"
                   carousel-button-position="end" carousel-button-style="chevrons"
                   wraps="1" horizontal-justification="left" label-font="NunitoExtraBold_ttf"
                   combo-background="00000000" combo-outline="00000000" combo-text="FF8376FF"
                   carousel-button-background="00000000" carousel-button-icon="B0FFFFFF"
                   tooltip="Interval: Sets the harmony note against the lead, snapped to the key and scale"/>
  <Text id="Effect 2 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
        pos-width="94.161%" pos-height="15.152%" text="INTERVAL" lookAndFeel="CustomLookAndFeel"
        font-size="13" justification="centred" stretch="1" font="NunitoExtraBold_ttf"
        label-text="FFFFFFFF" opacity="0.5"/>
</View>
```

**On/off button block**, shown for Tweak 2:

```xml
<View id="Tweak 2" class="nomargin" display="contents" pos-x="28.122%"
      pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
  <PropertyControl id="Tweak 2 Toggle" class="nomargin" pos-x="25%" pos-y="34.061%"
                   pos-width="50%" pos-height="30%" control-type="button"
                   parameter="macro_button_63" lookAndFeel="Basics" button-on="FF8376FF"
                   tooltip="Freeze: Holds the current phrase so it keeps bouncing back and forth"/>
  <Text id="Tweak 2 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
        pos-width="94.161%" pos-height="15.152%" text="FREEZE" lookAndFeel="CustomLookAndFeel"
        font-size="13" justification="centred" stretch="1" font="NunitoExtraBold_ttf"
        label-text="FFFFFFFF" opacity="0.5"/>
</View>
```

## B.6 Recipes

Each recipe shows the nodes to add. Net names such as `Audio_<Stem>_<stamp>` stand for new nets you create (A.2). `X` stands for whatever feeds that input.

### B.6.1 The lead target note

```xml
<mono_divide node-data="..." in-a="Audio_849298857444" in-b="100" out="Audio_CorrSemis_<stamp>"/>
<mono_add node-data="..." in-a="Audio_849298857443" in-b="Audio_CorrSemis_<stamp>" out="Audio_LeadTarget_<stamp>"/>
```

`Audio_LeadTarget_<stamp>` is the note the lead is tuned to. One copy serves every harmony voice.

### B.6.2 An in-key harmony voice

A harmony voice sits at an interval from the lead and is snapped to the key and scale, so a "third above" is a major or minor third depending on the note. It takes a second Pitch Quantizer, and a PSOLA Shifter fed from the mono input:

```xml
<mono_add node-data="..." in-a="Audio_LeadTarget_<stamp>" in-b="3.5" out="Audio_TenorWant_<stamp>"/>
<mono_pitchquantizer node-data="..." pitch="Audio_TenorWant_<stamp>" locked="Audio_849298857441"
                     flex="0" humanize="0" hold="60" hysteresis="30" correction="Audio_TenorSnap_<stamp>"/>
<mono_add node-data="..." in-a="350" in-b="Audio_TenorSnap_<stamp>" out="Audio_TenorStep_<stamp>"/>
<mono_pitchslew node-data="..." in="Audio_TenorStep_<stamp>" retune="Audio_849298857464"
                humanize-amount="0" curve-mode="0" out="Audio_TenorGlide_<stamp>"/>
<mono_add node-data="..." in-a="Audio_849298857447" in-b="Audio_TenorGlide_<stamp>" out="Audio_TenorCents_<stamp>"/>
<mono_psolashifter node-data="..." in-l="Audio_849298857439" cents="Audio_TenorCents_<stamp>" formant="0"
                   period="Audio_849298857448" lock="Audio_849298857441" out-l="Audio_Tenor_<stamp>"/>
```

How it works:
1. The lead target plus the interval in semitones (3.5 here) is the wanted note.
2. The second quantizer snaps that to the nearest scale note and outputs how far to move it, in cents.
3. The **step** (the interval x 100, so 350, plus that correction) is the harmony's distance from the lead in cents.
4. The step is glided by a Pitch Slew at the lead's retune time, so the harmony moves with the lead.
5. The PSOLA Shifter gets the lead shift plus the step, and outputs the harmony on `out-l` (one channel, from the mono input).

**Interval values.** Use the half-step values, which land between the two possible scale notes so the quantizer picks whichever is in the key:

| Interval | Above | Below |
|---|---|---|
| unison | 0.001 | |
| 2nd | 1.5 | -1.5 |
| 3rd | 3.5 | -3.5 |
| 4th | 5.4 | -5.4 |
| 5th | 6.6 | -6.6 |
| 6th | 8.5 | -8.5 |
| 7th | 10.5 | -10.5 |
| octave | 12 | -12 |
| 10th (octave + 3rd) | 15.5 | -15.5 |
| two octaves | 24 | -24 |

The `in-a` of the step Add is always the interval x 100 (3.5 gives 350, -6.6 gives -660).

**Settings on the harmony's Pitch Quantizer:**
- `hysteresis="30"` and `hold="60"`: set them as the factory Modes do. They only take effect when slide detection is off (see the lazy voice below).
- `hold` (ms) is the shortest time a harmony note is kept after it changes. After that, it changes only when another scale note is closer to the wanted note by more than the hysteresis. A held note keeps its note name; its octave still follows the lead, so a big leap in the lead is never cut short.
- `flex="0" humanize="0"` keep the harmony's snapping exact; without them the quantizer follows the plugin's Flex and Humanize knobs.

**A voice that changes note less often** (a lazy voice). Hold and hysteresis only apply while the quantizer doesn't see a slide, and the quantizer's `slide-sens` follows the plugin's own setting (0) unless it is wired, so on its own every pitch movement counts as a slide and switches the note straight away. For a lazy voice, set three ports on that voice's quantizer:
- `slide-sens="100000"` (semitones per second), which turns slide detection off. It has to be this high because the lead target jumps in a single step on every new note, which would otherwise count as a slide and switch the voice at once;
- `hold` of 300 to 1500 ms, so passing notes are ignored;
- `hysteresis` of 60 to 100 cents.

For a control, drive `hold` from a 0 to 1 knob through `mono_range` (for example `low="60" high="1500"`), and `hysteresis` from the same knob through a second Range (`low="30" high="100"`). Give the knob a readout of `value-min="60" value-max="1500" decimal-places="0" postfix=" ms"`.

**Intervals from a menu** (a Voicing or Interval menu) are still fixed between changes: turn the menu index into an interval with a Scanner (B.6.5), wire it into the first Add, multiply it by 100 with `mono_mult` for the step's `in-a`, and keep `hold="60"` and the Pitch Slew, as the Harmony example does.

**Moving intervals** (from a sequencer, an LFO or a random source, changing while a note is held): wire it in the same way, but set `hold="0"` and leave out the Pitch Slew, feeding the step straight into the last Add, so each step lands at once.

**Chords.** The quantizer snaps each voice to the scale on its own, so a set of intervals makes chords from the key: 3.5 and 6.6 above give the triad on whatever scale note the lead sings. A Voicing menu that offers a few interval sets (for example a triad above, a triad below, a spread voicing with an octave below) is the usual way to give the user a choice of chords. Chords from outside the key need the quantizer's `include-*` ports (B.8), which replace the plugin's scale for that voice.

**Instance limits matter here**: 8 PSOLA Shifters (one is used if the lead is on PSOLA) and 16 Pitch Quantizers (the base graph uses 1). Mono and stereo don't matter: one PSOLA Shifter per voice.

### B.6.3 Voice character and placement

- **Formant**: the PSOLA Shifter's `formant`, in cents, clamped to -2400 to 2400. A Formant knob on `macro_formant` times 100 moves the voices it is wired to. The lead is on the Circular Buffer, which has no formant, so the knob only moves the harmony voices unless the lead is moved to PSOLA (B.3, change 2). For a different character per voice, add a fixed offset per voice to the knob's cents with `mono_add`: roughly -400 to -200 for a deeper voice (bass, baritone), +150 to +300 for a lighter one (tenor). Negative is bigger and darker, positive smaller and brighter.
- **Level**: multiply a voice by a level with `mono_mult`.
- **Pan**: `mono_pan` takes a mono voice on `in` and a position on `pos` (0 left, 0.5 centre, 1 right), and has `out-l` and `out-r`. For a Width knob, set each voice's position with `mono_range`: `in` = the width knob value (0 to 1), `low="0.5"`, `high` = the voice's far position (0, 0.25, 0.75 or 1), so at zero width every voice is in the centre.
- **Summing**: add the left outputs together and the right outputs together with `mono_add` (or a `mono_mixer` for four inputs), giving one stereo pair for the effect.
- **Timing**: `mono_delay` (`time` in seconds) makes a voice late, for a looser group sound. Only 4 are available.

### B.6.4 Blend and the output

Blend fades from the tuned lead to the effect, with both at full level in the middle:

```xml
<PropertyControl node-data="x=36,y=1240,minimise=1" id="Blend" display-colour="Lime"
                 visible="0" parameter="macro_blend" control-type="slider"
                 default="50" property-variable="50" target-value="Blend:target_value_<stamp>"
                 pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
<mono_mult node-data="..." in-a="Blend:target_value_<stamp>" in-b="0.01" out="Audio_Blend01_<stamp>"/>
<mono_range node-data="..." in="Audio_Blend01_<stamp>" low="2" high="0" out="Audio_DryRaw_<stamp>"/>
<mono_min node-data="..." in-a="1" in-b="Audio_DryRaw_<stamp>" out="Audio_Dry_<stamp>"/>
<mono_range node-data="..." in="Audio_Blend01_<stamp>" low="0" high="2" out="Audio_WetRaw_<stamp>"/>
<mono_min node-data="..." in-a="1" in-b="Audio_WetRaw_<stamp>" out="Audio_Wet_<stamp>"/>
```

Then delete the base `mono_out` and write the output: the lead (`Audio_849298857449` / `Audio_849298857450`) times Dry, plus the effect's left and right times Wet:

```xml
<mono_mult node-data="..." in-a="Audio_849298857449" in-b="Audio_Dry_<stamp>" out="Audio_LeadL_<stamp>"/>
<mono_mult node-data="..." in-a="Audio_849298857450" in-b="Audio_Dry_<stamp>" out="Audio_LeadR_<stamp>"/>
<mono_mult node-data="..." in-a="Audio_EffectL_<stamp>" in-b="Audio_Wet_<stamp>" out="Audio_WetL_<stamp>"/>
<mono_mult node-data="..." in-a="Audio_EffectR_<stamp>" in-b="Audio_Wet_<stamp>" out="Audio_WetR_<stamp>"/>
<mono_add node-data="..." in-a="Audio_LeadL_<stamp>" in-b="Audio_WetL_<stamp>" out="Audio_OutL_<stamp>"/>
<mono_add node-data="..." in-a="Audio_LeadR_<stamp>" in-b="Audio_WetR_<stamp>" out="Audio_OutR_<stamp>"/>
<mono_out node-data="..." in-l="Audio_OutL_<stamp>" in-r="Audio_OutR_<stamp>"/>
```

Several voices at full level add up: scale a group of three or more voices down (multiply each by about 0.7, or the sum by 0.5) so the effect doesn't clip.

### B.6.5 Menus as values

A menu's PropertyControl outputs its index (0, 1, 2 ...). Turn an index into a value with `mono_scanner`: `position` = the index, `in-0` to `in-7` = the value for each item. For more than 8 items, use two Scanners: the second's position is the index minus 8 (`mono_sub`), and a `mono_xfade` picks between them with `pos` = (index greater than 7.5) from `mono_greaterthan`. A voice that a menu turns off: multiply it by a Scanner output of 1 or 0.

### B.6.6 Tempo-synced times and rates

- `mono_sync` outputs the host `tempo` in BPM, `bar` (a 0 to 1 ramp every bar) and `transport` (1 while playing). Only one is available.
- A time of N beats in seconds: N x 60 / tempo (`mono_divide` with `in-a="60"`, `in-b` = tempo, then `mono_mult` by N).
- `mono_lfo` with `sync="1"` (the default) reads `freq` as cycles per bar.
- Tempo-synced modules only move while the host transport is playing.

### B.6.7 Space and tone

- Reverbs take a stereo pair (`in-l`, `in-r`), with `decay` and a dry/wet blend: `dry-wet` on the Vintage reverbs, `mix` on Shimmer. The factory Modes range a 0 to 1 Space knob to a `dry-wet` of 0 to 0.5 with `mono_range`, and feed the reverb only the effect voices, not the lead. Each reverb type exists **once**: `fx_vintageroom`, `fx_vintagechamber`, `fx_vintageplate`, `fx_vintagehall`, `fx_shimmer`. Put the whole effect through one reverb rather than one per voice.
- Tone: `mono_fourpolefilter` with `freq` in Hz and the low-pass output `lp2`. For a Tone knob, square the 0 to 1 knob (`mono_mult` of the knob by itself) and range it from 600 to 18000 Hz.

### B.6.8 New notes and held notes

- **New note**: the target note `Audio_849298857482` changes by a whole number on every new note. `mono_dlt` of it, then `mono_abs`, then `mono_greaterthan` with `in-b="0.5"` gives a one-sample trigger on each new note. Use it on a `mono_sah` `trig` to sample a value once per note (a random interval per note, or a voice that only updates on new notes).
- **Held time**: `mono_slew` with `rise` in seconds and `fall="0"`, fed by Locked times (not new note), ramps up while a note is held and drops to 0 on each new note.

### B.6.9 Using the factory Modes

The `examples/` folder of the repository holds every factory Mode, named `<Folder>--<Name>.mode`. Each starts with a Comment saying what it does. Close relatives of common requests:

| Request | Factory Mode |
|---|---|
| One harmony voice | Harmony |
| Upper and lower harmonies | Duet |
| A choir, stacked voices | Choir, Choir XL, Stack, Gospel Wall, Backing Vocals |
| Doubles, thickening | Double, Five Doubles, Swarm |
| Character per voice | Formant Choir, Monster |
| Moving harmony lines | Harmony Seq, Progression |
| Stutters, glitches | Stutter, Glitch Gate, Tape Stop |
| Synths following the voice | Sub, Synth Chord, Tracker Synth |

## B.7 Checklist

Check every item before answering:

1. The file starts with the XML declaration and `<template selective-load="1">`, has the 15 PARAM lines, and has all three guiNodes.
2. The base graph is present and unchanged, apart from the allowed changes in B.3 (base `mono_out` deleted if you wrote your own, lead swapped to PSOLA if you did that).
3. Exactly one `mono_out` path feeds the output: either the base one or yours, not both (unless you mean to add a second signal to it).
4. Every module type and every port id is in the module reference (B.8). No invented ports.
5. Every `Audio_` net has exactly one output driving it and at least one input reading it. No net is used for two different signals.
6. Every value name a module reads comes from a PropertyControl in the patch, and every PropertyControl's value is read somewhere.
7. Instance counts are within each module's limit (`xN` in B.8), counting the base graph's own modules.
8. Each of the five slots has one PropertyControl in the patch and one block on the panels, both naming the same parameter. Menus use the same `definitions` in both.
9. Labels, tooltips and the Effect Type label are set, and the default value of every control is sensible: the Mode should sound good the moment it loads.
10. No exponent numbers, no characters outside ASCII, every attribute value in double quotes.

## B.8 Module reference: the Mega Tune collection

Each module lists its type, its display name, how many can be used (`xN`), its folder, and `(minimised)` if its box starts minimised. Then each port: `in` or `out`, its id, its name, its type, whether it is hidden, its default when unwired, its named choices, and what it does.

```
mono_input  "Input" / "Plugin Input"  x1  [Outputs & Sections]  (minimised)
    Outputs the audio coming into the plugin, left and right, so the patch can process it
    out  out-l            In L             <audio>   Outputs the left channel of the plugin input
    out  out-r            In R             <audio>   Outputs the right channel of the plugin input
mono_midiin  "MIDI In" / "MIDI Input"  x1  [Outputs & Sections]  (minimised)
    Outputs the incoming MIDI note and controller signals so they can be patched into the rack
    out  midi_pitch       Pitch            <audio>   Outputs the note pitch, 0 to 1 where each 0.1 is one octave
    out  midi_gate        Gate             <audio>   Outputs the note gate, its level is the velocity of the note
    out  pressure         Aftertouch       <audio>   Outputs the aftertouch (how hard the keys are pressed while held)
    out  pitchbend        Pitch Bend       <audio>   Outputs the pitch bend wheel, 0 at rest, positive up and negative down
    out  mod_wheel        Mod Wheel        <audio>   Outputs the modulation wheel (MIDI CC 1)
    out  cc_2             CC 2             <audio>   Outputs MIDI continuous controller 2
    out  cc_3             CC 3             <audio>   Outputs MIDI continuous controller 3
    out  cc_4             CC 4             <audio>   Outputs MIDI continuous controller 4
mono_sync  "Sync" / "Sync"  x1  [Outputs & Sections]  (minimised)
    Outputs the host transport as signals: a ramp over 32 bars, a ramp per bar, the tempo and a playing flag
    out  sync             Sync             <audio>   Outputs the song position as a ramp from 0 to 1 over 32 bars
    out  bar              Bar              <audio>   Outputs the song position as a ramp from 0 to 1 every bar
    out  tempo            Tempo            <audio>   Host tempo in BPM
    out  transport        Playing          <audio>   1 while the transport is playing
mono_add  "+" / "Add"  x48  [Arithmetic]  (minimised)
    Adds A and B together. Use it to combine two modulation signals, mix two audio signals or add an offset to a signal
    in   in-a             A                <audioValue>   First input
    in   in-b             B                <audioValue>   Second input
    out  out              Out              <audio>   Outputs A and B added together
mono_mult  "x" / "Multiply"  x48  [Arithmetic]  (minimised)
    Multiplies A by B. Multiplying a sound by an envelope controls its level, multiplying two sounds gives ring modulation
    in   in-a             A                <audioValue>   First input
    in   in-b             B                <audioValue>   Second input
    out  out              Out              <audio>   Outputs A multiplied by B
mono_divide  "/" / "Divide"  x48  [Arithmetic]  (minimised)
    Divides A by B. If B is very close to 0 it is held just away from 0, so the output never jumps to infinity
    in   in-a             A                <audioValue>   The number to be divided
    in   in-b             B                <audioValue>  default=1   The number to divide by
    out  out              Out              <audio>   Outputs A divided by B
mono_scale  "Scale & Offs" / "Scale & Offset"  x48  [Range]  (minimised)
    Multiplies the input by Scale and then adds Offset. Use it to rescale a signal so it fits the range another module expects
    in   in               In               <audioValue>   Signal input
    in   scale            Scale            <audioValue>  default=1   Sets the amount the input is multiplied by
    in   offset           Offset           <audioValue>  default=0   Sets the amount added to the input after scaling
    out  out              Out              <audio>   Outputs the scaled and offset signal
mono_range  "Range" / "Range"  x24  [Range]  (minimised)
    Maps a 0 to 1 signal onto the range between Low and High, 0 gives Low and 1 gives High. The input is not clipped, so values past 0 or 1 go past the ends
    in   in               In               <audioValue>   Signal input, 0 to 1
    in   low              Low              <audioValue>  default=0   Sets the output when the input is 0
    in   high             High             <audioValue>  default=1   Sets the output when the input is 1
    out  out              Out              <audio>   Outputs the ranged signal
mono_tanh  "Tanh" / "Tanh"  x24  [Shaping]  (minimised)
    A soft clipper that saturates the signal smoothly, never going beyond plus or minus 1
    in   in               In               <audioValue>   Signal input, drive it harder for more saturation
    out  out              Out              <audio>   Saturated output
mono_onepole  "1-Pole Smoother" / "1-Pole Smoother"  x16  [Time & State]  (minimised)
    An analog style smoother for control signals. Depth 0 is bypass and 1 is almost frozen
    in   in               In               <audioValue>   Signal input
    in   depth            Depth            <audioValue>  default=0   Sets the amount of smoothing, 0 is bypass and 1 is almost frozen
    out  out              Out              <audio>   Smoothed output
mono_sah  "S&H" / "Sample & Hold"  x16  [Time & State]  (minimised)
    Samples the input each time the trigger rises and holds that value until the next trigger
    in   in               In               <audioValue>   Signal to sample
    in   trig             Trig             <audioValue>   Trigger input, samples the input on each rise past 0
    out  out              Out              <audio>   Held value
mono_delay  "Delay" / "Delay"  x4  [Time & State]  (minimised)
    A delay line with the time set in seconds, up to 10. Short times give comb filter and phasing effects
    in   in               In               <audio>   Signal input
    in   time             Time             <audioValue>   Sets the delay time in seconds
    out  out              Out              <audio>   Delayed output
mono_sub  "-" / "Subtract"  x24  [Arithmetic]  (minimised)
    Subtracts B from A. Use it to find the difference between two signals or to take an offset away from a signal
    in   in-a             A                <audioValue>   First input, the value to subtract from
    in   in-b             B                <audioValue>   Second input, the value subtracted from A
    out  out              Out              <audio>   Outputs A minus B
mono_min  "Min" / "Minimum"  x16  [Arithmetic]  (minimised)
    Outputs whichever of A and B is the smaller value. Use it to put a ceiling on a signal, as the output can never rise above the smaller input
    in   in-a             A                <audioValue>   First input
    in   in-b             B                <audioValue>   Second input
    out  out              Out              <audio>   Outputs the smaller of the two inputs
mono_max  "Max" / "Maximum"  x16  [Arithmetic]  (minimised)
    Outputs whichever of A and B is the larger value. Use it to put a floor under a signal, as the output can never drop below the larger input
    in   in-a             A                <audioValue>   First input
    in   in-b             B                <audioValue>   Second input
    out  out              Out              <audio>   Outputs the larger of the two inputs
mono_mod  "%" / "Modulo"  x16  [Arithmetic]  (minimised)
    Wraps A back to 0 each time it reaches B (the remainder of A divided by B)
    in   in-a             A                <audioValue>   First input, the value that is wrapped
    in   in-b             B                <audioValue>   Second input, the value A wraps around at
    out  out              Out              <audio>   Outputs the remainder of A divided by B
mono_abs  "Abs" / "Absolute"  x16  [Arithmetic]  (minimised)
    The absolute value of the signal (negative values are made positive). Use it to turn a signal that swings both ways into one that only goes above zero
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Outputs the absolute value (negative values are made positive)
mono_neg  "Negate" / "Negate"  x16  [Arithmetic]  (minimised)
    Inverts the signal (positive values become negative and negative values become positive). Use it to flip the direction of a modulation signal
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Outputs the inverted signal
mono_vca  "VCA" / "VCA"  x24  [Mixing]  (minimised)
    A VCA (voltage controlled amplifier), used to control the level of signals. Includes a smoother to smooth out sharp transitions in the control signal
    in   in               In               <audioValue>   Signal input
    in   amount           Control          <audioValue>  default=1   Controls the level of the signal, 1 is full level and negative values invert the signal
    in   smooth           Smooth           <audioValue>  default=0   Sets how much the control signal is smoothed, 0 is off and 1 is about one second
    out  out              Out              <audio>   Scaled signal
mono_uni2bi  "Uni2Bi" / "Uni To Bipolar"  x16  [Range]  (minimised)
    Converts a signal from 0 to 1 into -1 to 1, so an envelope or ramp can drive an input that expects a signal swinging above and below zero
    in   in               In               <audioValue>   Signal input, 0 to 1
    out  out              Out              <audio>   Outputs the signal converted to -1 to 1
mono_bi2uni  "Bi2Uni" / "Bi To Unipolar"  x16  [Range]  (minimised)
    Converts a signal from -1 to 1 into 0 to 1, so an LFO or audio signal can drive an input that expects a 0 to 1 signal
    in   in               In               <audioValue>   Signal input, -1 to 1
    out  out              Out              <audio>   Outputs the signal converted to 0 to 1
mono_xfade  "Crossfade" / "Crossfade"  x20  [Mixing]  (minimised)
    Fades between two signals, A at Position 0 and B at Position 1, with an even mix of both at 0.5. Use it to blend or morph between two sources
    in   in-a             A                <audioValue>   First input, heard when Position is 0
    in   in-b             B                <audioValue>   Second input, heard when Position is 1
    in   pos              Position         <audioValue>   Sets the blend position, 0 is all A and 1 is all B
    out  out              Out              <audio>   Blended output
mono_mixer  "Mixer" / "Mixer"  x24  [Mixing]
    A four input mixer with a level control for each input. Unwired levels are at full level
    in   in-1             In 1             <audioValue>   First input
    in   in-2             In 2             <audioValue>   Second input
    in   in-3             In 3             <audioValue>  [hidden]   Third input
    in   in-4             In 4             <audioValue>  [hidden]   Fourth input
    in   lvl-1            Lvl 1            <audioValue>  [hidden]  default=1   Sets the level of input 1, 1 is full level
    in   lvl-2            Lvl 2            <audioValue>  [hidden]  default=1   Sets the level of input 2, 1 is full level
    in   lvl-3            Lvl 3            <audioValue>  [hidden]  default=1   Sets the level of input 3, 1 is full level
    in   lvl-4            Lvl 4            <audioValue>  [hidden]  default=1   Sets the level of input 4, 1 is full level
    out  out              Out              <audio>   Mix output
mono_pan  "Panner" / "Panner"  x24  [Mixing]  (minimised)
    Pans a mono signal across the stereo field, 0 is hard left and 1 is hard right. Equal power, so the level stays constant across the sweep
    in   in               In               <audioValue>   Signal input, mono
    in   pos              Pos              <audioValue>  default=0.5   Sets the pan position, 0 is left, 0.5 is centre and 1 is right
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
mono_scanner  "Scanner" / "Scanner"  x16  [Mixing]
    Selects one of eight inputs with Position 0 to 7, values in between crossfade linearly between neighbouring inputs
    in   position         Position         <audioValue>  default=0   Selects the input, 0 to 7, values in between crossfade between neighbouring inputs
    in   in-0             In 0             <audioValue>   Input 0, heard when Position is 0
    in   in-1             In 1             <audioValue>   Input 1, heard when Position is 1
    in   in-2             In 2             <audioValue>   Input 2, heard when Position is 2
    in   in-3             In 3             <audioValue>   Input 3, heard when Position is 3
    in   in-4             In 4             <audioValue>   Input 4, heard when Position is 4
    in   in-5             In 5             <audioValue>   Input 5, heard when Position is 5
    in   in-6             In 6             <audioValue>   Input 6, heard when Position is 6
    in   in-7             In 7             <audioValue>   Input 7, heard when Position is 7
    out  out              Output           <audio>   Selected output
mono_router  "Router" / "Router"  x16  [Mixing]
    Sends one input to one of eight outputs with Position 0 to 7, values in between split it linearly between neighbouring outputs
    in   position         Position         <audioValue>  default=0   Selects the output, 0 to 7, values in between split the input between neighbouring outputs
    in   in               Input            <audioValue>   Signal input
    out  out-0            Out 0            <audio>   Output 0, carries the input when Position is 0
    out  out-1            Out 1            <audio>   Output 1, carries the input when Position is 1
    out  out-2            Out 2            <audio>   Output 2, carries the input when Position is 2
    out  out-3            Out 3            <audio>   Output 3, carries the input when Position is 3
    out  out-4            Out 4            <audio>   Output 4, carries the input when Position is 4
    out  out-5            Out 5            <audio>   Output 5, carries the input when Position is 5
    out  out-6            Out 6            <audio>   Output 6, carries the input when Position is 6
    out  out-7            Out 7            <audio>   Output 7, carries the input when Position is 7
mono_greaterthan  ">" / "Greater Than"  x16  [Logic]  (minimised)
    Outputs 1 when A is greater than B, otherwise outputs 0. Use it to make a gate that switches on when a signal rises past a threshold
    in   in-a             A                <audioValue>   Input A, the signal being compared
    in   in-b             B                <audioValue>   Input B, the value that A is compared against
    out  out              Out              <audio>   Outputs 1 when A is greater than B
mono_lessthan  "<" / "Less Than"  x16  [Logic]  (minimised)
    Outputs 1 when A is less than B, otherwise outputs 0. Use it to make a gate that switches on when a signal drops below a threshold
    in   in-a             A                <audioValue>   Input A, the signal being compared
    in   in-b             B                <audioValue>   Input B, the value that A is compared against
    out  out              Out              <audio>   Outputs 1 when A is less than B
mono_equalto  "==" / "Equal To"  x16  [Logic]  (minimised)
    Outputs 1 when A is equal to B, otherwise outputs 0. Use it to detect the moment a signal hits an exact value
    in   in-a             A                <audioValue>   Input A, the signal being compared
    in   in-b             B                <audioValue>   Input B, the value that A is compared against
    out  out              Out              <audio>   Outputs 1 when A is equal to B
mono_greaterorequal  ">=" / "Greater Or Equal To"  x16  [Logic]  (minimised)
    Outputs 1 when A is greater than or equal to B, otherwise outputs 0. Use it to make a gate that stays on while a signal is at or above a threshold
    in   in-a             A                <audioValue>   Input A, the signal being compared
    in   in-b             B                <audioValue>   Input B, the value that A is compared against
    out  out              Out              <audio>   Outputs 1 when A is greater than or equal to B
mono_lessorequal  "<=" / "Less Than Or Equal To"  x16  [Logic]  (minimised)
    Outputs 1 when A is less than or equal to B, otherwise outputs 0. Use it to make a gate that stays on while a signal is at or below a threshold
    in   in-a             A                <audioValue>   Input A, the signal being compared
    in   in-b             B                <audioValue>   Input B, the value that A is compared against
    out  out              Out              <audio>   Outputs 1 when A is less than or equal to B
mono_notequal  "!=" / "Not Equal"  x16  [Logic]  (minimised)
    Outputs 1 when A is not equal to B, otherwise outputs 0. Use it to detect any change away from a set value
    in   in-a             A                <audioValue>   Input A, the signal being compared
    in   in-b             B                <audioValue>   Input B, the value that A is compared against
    out  out              Out              <audio>   Outputs 1 when A is not equal to B
mono_wincmp  "Window Comp" / "Window Comp"  x16  [Logic]  (minimised)
    Outputs 1 when the input is between Lo and Hi, otherwise outputs 0. Use it to make a gate that is only on while a signal sits within a set range
    in   in               In               <audioValue>   Signal input
    in   lo               Lo               <audioValue>   Sets the low edge of the window
    in   hi               Hi               <audioValue>  default=1   Sets the high edge of the window
    out  out              Out              <audio>   Outputs 1 when the input is inside the window
mono_and  "and" / "And"  x16  [Logic]  (minimised)
    Outputs 1 when both inputs are high, otherwise outputs 0. Use it to combine two gates so that both have to be on for anything to pass
    in   in-a             A                <audioValue>   First gate
    in   in-b             B                <audioValue>   Second gate
    out  out              Out              <audio>   Outputs 1 when both gates are on
mono_or  "or" / "Or"  x16  [Logic]  (minimised)
    Outputs 1 when either input is high, otherwise outputs 0. Use it to merge two gate or trigger streams into one
    in   in-a             A                <audioValue>   First gate
    in   in-b             B                <audioValue>   Second gate
    out  out              Out              <audio>   Outputs 1 when either gate is on
mono_not  "not" / "Not"  x16  [Logic]  (minimised)
    Inverts a gate signal, on becomes off and off becomes on. Use it to turn the gaps in a rhythm into gates, or to flip a switch
    in   in               In               <audioValue>   Gate input
    out  out              Out              <audio>   Inverted gate
mono_xor  "xor" / "Xor"  x16  [Logic]  (minimised)
    Outputs 1 when exactly one input is high, otherwise outputs 0. Use it to get gates only where two rhythms differ
    in   in-a             A                <audioValue>   First gate
    in   in-b             B                <audioValue>   Second gate
    out  out              Out              <audio>   Outputs 1 when exactly one gate is on
mono_wrap  "Wrap" / "Wrap"  x16  [Shaping]  (minimised)
    Wraps the signal into -1 to 1, values past either edge come back in from the other side
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Wrapped signal
mono_wrap01  "Wrap 0-1" / "Wrap 0-1"  x16  [Shaping]  (minimised)
    Wraps the signal into 0 to 1, values past either edge come back in from the other side
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Wrapped signal
mono_clip  "Clip" / "Clip"  x16  [Shaping]  (minimised)
    Clips the signal to -1 to 1, anything beyond is flattened. Use it to keep a signal within safe limits or as a hard clipping distortion
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Clipped signal
mono_clip01  "Clip 0-1" / "Clip 0-1"  x16  [Shaping]  (minimised)
    Clips the signal to 0 to 1, anything beyond is flattened. Use it to keep a control signal within the range other modules expect
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Clipped signal
mono_fold  "Fold" / "Fold"  x16  [Shaping]  (minimised)
    Folds the signal back at -1 and 1 instead of clipping, adding bright harmonics. Drive the input harder for more folds and a buzzier tone
    in   in               In               <audioValue>   Signal input, drive it past 1 to fold
    out  out              Out              <audio>   Folded signal
mono_quant  "Quantise" / "Quantise"  x16  [Shaping]  (minimised)
    Snaps the input to a number of steps, for example 4 steps gives 0, 0.25, 0.5, 0.75 and 1
    in   in               In               <audioValue>   Signal input
    in   steps            Steps            <audioValue>  default=12   Sets the number of steps the signal is snapped to
    out  out              Out              <audio>   Stepped signal
mono_curve  "Curve" / "Curve"  x16  [Shaping]  (minimised)
    Bends the response of a 0 to 1 signal, 0 is straight, above 0 starts slow and finishes fast, below 0 the opposite
    in   in               In               <audioValue>   Signal input
    in   amount           Amount           <audioValue>  default=0   Sets the curve, 0 is straight, above 0 starts slow and ends fast, below 0 starts fast and ends slow
    out  out              Out              <audio>   Curved signal
mono_smooth  "Smooth" / "Smooth"  x16  [Time & State]  (minimised)
    Smooths steps in a value signal with a fixed 10 ms slew, to remove clicks
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Smoothed signal
mono_slew  "Slew" / "Slew Limiter"  x16  [Time & State]  (minimised)
    Limits how fast the signal can rise and fall in a straight line, with separate rise and fall times. Use it for portamento or to soften steps
    in   in               In               <audioValue>   Signal input
    in   rise             Rise             <audioValue>  default=0.01   Sets the rise time in seconds for a change of 1, smaller changes take proportionally less, 0 is instant
    in   fall             Fall             <audioValue>  default=0.01   Sets the fall time in seconds for a change of 1, smaller changes take proportionally less, 0 is instant
    out  out              Out              <audio>   Slew limited signal
mono_tnh  "Track & Hold" / "Track & Hold"  x8  [Time & State]  (minimised)
    Passes the input while the gate is high and holds the last value while the gate is low. Use it to freeze a modulation signal on demand
    in   in               In               <audioValue>   Signal input
    in   gate             Gate             <audioValue>  default=1   High tracks, low holds
    out  out              Out              <audio>   Tracked or held value
mono_dcblock  "DC Block" / "DC Blocker"  x8  [Filters]  (minimised)
    Removes DC offset from the signal so it sits centred on zero. Use it after modules that can leave a signal drifting off centre
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   DC free signal
mono_dlt  "Delta" / "Delta"  x8  [Time & State]  (minimised)
    Outputs the change in the input from one sample to the next. A still signal reads 0 and a fast moving one reads large, useful for detecting movement
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Per sample change
mono_envfol  "Follower" / "Env Follower"  x16  [Time & State]  (minimised)
    Follows the level of the input signal and outputs it as a control signal, with separate attack and release times
    in   in               In               <audioValue>   Signal input
    in   attack           Attack           <audioValue>  default=0.005   Sets how quickly the output rises to follow a louder input, in seconds, 0 is instant
    in   release          Release          <audioValue>  default=0.1   Sets how quickly the output falls after the input drops, in seconds, 0 is instant
    out  out              Out              <audio>   Envelope level
mono_peakhold  "Peak" / "Peak Hold"  x8  [Time & State]  (minimised)
    Holds the highest input level seen until reset, then starts again from zero. Use it to catch peaks for metering or to drive a control from the loudest hit
    in   in               In               <audioValue>   Signal input
    in   reset            Reset            <audioValue>   Rising edge clears the peak
    out  out              Out              <audio>   Held peak
mono_phasor  "Phasor" / "Phasor"  x24  [Generators]  (minimised)
    Outputs a ramp rising from 0 to 1 at a rate set in Hz. The basic building block for driving the sequencer modules and shapers, a negative rate runs it backwards
    in   rate             Rate             <audioValue>  default=1   Sets the rate of the ramp in Hz, negative values run it backwards
    out  out              Out              <audio>   Rising ramp 0 to 1
mono_noise  "Noise" / "Noise"  x16  [Generators]  (minimised)
    Outputs white noise between -1 and 1. Feed it into a filter for texture, or into Sample & Hold for stepped random modulation
    out  out              Out              <audio>   White noise
mono_pulse  "Pulse Train" / "Pulse Train"  x8  [Generators]  (minimised)
    Outputs square pulses at a rate set in Hz, Width sets how long each pulse stays on
    in   rate             Rate             <audioValue>  default=1   Sets the rate of the pulses in Hz
    in   width            Width            <audioValue>  default=0.5   Sets how much of each cycle the pulse stays on, 0.5 is a square wave
    out  out              Out              <audio>   Pulse train of 0s and 1s
mono_g2t  "Gate To Trig" / "Gate To Trig"  x16  [Logic]  (minimised)
    Turns a gate into a single sample trigger on its rising edge. Use it in front of inputs that expect a short trigger rather than a held gate
    in   in               In               <audioValue>   Gate input
    out  out              Out              <audio>   Single sample trigger
mono_flipflop  "Flip Flop" / "Flip Flop"  x8  [Logic]  (minimised)
    Toggles the output between 0 and 1 on each trigger, Reset forces it back to 0
    in   trig             Trigger          <audioValue>   Toggles the output on each rising edge
    in   reset            Reset            <audioValue>   Rising edge forces the output to 0
    out  out              Out              <audio>   Toggled state, 0 or 1
mono_schmitt  "Schmitt" / "Schmitt Gate"  x8  [Logic]  (minimised)
    A gate with hysteresis, switches on above the high threshold and off below the low threshold, so it will not chatter on a noisy signal
    in   in               In               <audioValue>   Signal input
    in   lo               Low Thres        <audioValue>  default=0.3   Sets the level the gate switches off below
    in   hi               High Thres       <audioValue>  default=0.7   Sets the level the gate switches on above
    out  out              Out              <audio>   Gate output, 0 or 1
mono_clkdiv  "Clock Div" / "Clock Divider"  x8  [Logic]  (minimised)
    Passes every Nth clock gate through at its full length and level, to make slower clocks. Division 4 turns a 16th note clock into quarter notes
    in   in               In               <audioValue>   Clock input, any rise above zero counts as a clock
    in   div              Division         <audioValue>  default=2   Sets how many clock gates make one output gate, minimum 1
    out  out              Out              <audio>   Outputs every Nth clock gate at its full length and level
mono_randhold  "Rand Hold" / "Random Hold"  x8  [Generators]  (minimised)
    Outputs a new random value between 0 and 1 on each trigger and holds it until the next
    in   trig             Trigger          <audioValue>   Rising edge generates a new random value
    out  out              Out              <audio>   Held random value, 0 to 1
mono_probgate  "Prob Gate" / "Probability Gate"  x8  [Logic]  (minimised)
    Passes each incoming gate with a set probability, for random variation in rhythms. At Prob 0.7 roughly seven in ten gates get through
    in   in               In               <audioValue>   Gate input, each gate is either passed whole or blocked
    in   prob             Prob             <audioValue>  default=0.5   Sets the chance of each gate passing, 0 passes none and 1 passes all
    out  out              Out              <audio>   Outputs the gates that pass, at their full length and level
mono_barstohz  "Bars To Hz" / "Bars To Hz"  x16  [Sequencing]  (minimised)
    Converts a duration in bars at a tempo to a frequency in Hz, so ramps and LFOs can follow the song
    in   bars             Bars             <audioValue>  default=1   Sets the duration in bars, 1 is a bar and 0.25 is a beat
    in   bpm              BPM              <audioValue>  default=120   Tempo in BPM, wire the Sync Tempo output here
    out  out              Out              <audio>   Frequency in Hz
mono_driver  "Driver" / "Position Driver"  x24  [Sequencing]
    A ramp from 0 to 1 at a rate set in Hz, or in cycles per bar when Sync is on, with FM, a reset input, a one shot mode and a Quantise grid that lands resets on the beat. Use it to drive the sequencer modules
    in   freq             Frequency        <audioValue>  default=1   Sets the rate in Hz, or in cycles per bar when Sync is on (1 is one cycle per bar)
    in   reset            Reset            <audioValue>   Rising edge restarts the ramp from 0, on the next grid line when Quantise is set
    in   fm               FM               <audioValue>   Added to the ramp, wrapped in Loop and clipped in One Shot
    in   oneshot          One Shot         <audioValue>  default=0  choices=Loop|One Shot   Loop or stop after one cycle, on means the ramp runs once and stops until the next reset
    in   sync             Sync             <audioValue>  default=1  choices=Free|Sync   Host sync on/off, when on Frequency is read as cycles per bar. With Reset unwired the phase follows the song position too, with Reset wired set Quantise to land resets on the grid
    in   quantise         Quantise         <audioValue>  default=0  choices=Off|1/16|1/8|1/4|1/2|Bar|2 Bars|4 Bars|8 Bars   Holds a reset until the next grid line of the host position. A reset just after a line fires at once. Off resets straight away, as does a stopped transport
    out  out              Position         <audio>   Position ramp 0 to 1
    out  running          Running          <audio>   1 while the ramp is running
mono_starttrig  "Start Trig" / "Start Trigger"  x8  [Sequencing]  (minimised)
    Outputs a trigger each time the incoming position ramp restarts. Use it to reset envelopes, LFOs or other modules at the start of every cycle
    in   in               Position         <audioValue>   Position ramp input
    out  out              Out              <audio>   Trigger on position restart
mono_posfx  "Pos FX" / "Position Effects"  x8  [Sequencing]
    Applies up to eight effects to a position ramp, each stage with its own mode and amount, for musical variation of the sequence. Modes: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   pos              Position         <audioValue>   Position ramp input
    in   max-steps        Max Steps        <audioValue>  default=8   Sets the number of steps per cycle, match it to your sequence length
    in   sub-steps        Sub Steps        <audioValue>  default=1   Sets the number of sub steps within each step, used by the step based modes
    in   mode-1           Mode 1           <audioValue>  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 1: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-2           Mode 2           <audioValue>  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 2: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-3           Mode 3           <audioValue>  [hidden]  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 3: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-4           Mode 4           <audioValue>  [hidden]  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 4: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-5           Mode 5           <audioValue>  [hidden]  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 5: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-6           Mode 6           <audioValue>  [hidden]  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 6: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-7           Mode 7           <audioValue>  [hidden]  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 7: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   mode-8           Mode 8           <audioValue>  [hidden]  default=0  choices=Thru|Fast|Fast Loop|Fast Clip|Speed Up|Slow Down|Reverse|Ping Pong|Pong Ping|Jitter|Rand Step|Pattern|Rand Reverse|Repeat|Enable|Hold|Mod|Play Odd|Play Even|Probability   Sets the effect for stage 8: 0 off, 1 fast, 2 fast loop, 3 fast clip, 4 speed up, 5 slow down, 6 reverse, 7 ping pong, 8 pong ping, 9 jitter, 10 rand step, 11 pattern, 12 rand reverse, 13 repeat
    in   param-1          Param 1          <audioValue>  default=0   Sets the amount for effect 1: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-2          Param 2          <audioValue>  default=0   Sets the amount for effect 2: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-3          Param 3          <audioValue>  [hidden]  default=0   Sets the amount for effect 3: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-4          Param 4          <audioValue>  [hidden]  default=0   Sets the amount for effect 4: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-5          Param 5          <audioValue>  [hidden]  default=0   Sets the amount for effect 5: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-6          Param 6          <audioValue>  [hidden]  default=0   Sets the amount for effect 6: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-7          Param 7          <audioValue>  [hidden]  default=0   Sets the amount for effect 7: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    in   param-8          Param 8          <audioValue>  [hidden]  default=0   Sets the amount for effect 8: speed multiple for the fast modes, jitter amount, pattern number 1 to 14, reverse probability or repeat count
    out  out              Position         <audio>   Processed position ramp
    out  step             Step             <audio>   Outputs the current step number
mono_posdiv  "Pos Div" / "Position Divider"  x16  [Sequencing]
    Splits a position ramp into up to four consecutive sub ramps, each output plays a full 0 to 1 ramp during its section
    in   pos              Position         <audioValue>   Position ramp input
    in   num              Divisions        <audioValue>  default=4   Sets the number of sub ramps, 1 to 4
    in   mute-1           Mute 1           <audioValue>  [hidden]  default=1   Enables output 1, off mutes it
    in   mute-2           Mute 2           <audioValue>  [hidden]  default=1   Enables output 2, off mutes it
    in   mute-3           Mute 3           <audioValue>  [hidden]  default=1   Enables output 3, off mutes it
    in   mute-4           Mute 4           <audioValue>  [hidden]  default=1   Enables output 4, off mutes it
    out  out-1            Position 1       <audio>   Sub ramp 1, a 0 to 1 ramp during section 1
    out  out-2            Position 2       <audio>   Sub ramp 2, a 0 to 1 ramp during section 2
    out  out-3            Position 3       <audio>   Sub ramp 3, a 0 to 1 ramp during section 3
    out  out-4            Position 4       <audio>   Sub ramp 4, a 0 to 1 ramp during section 4
mono_possplit  "Pos Split" / "Position Splitter"  x16  [Sequencing]
    Splits a position ramp into up to four windows, each with its own rate multiplier and mute, with 6 modes for how the windows are sized
    in   pos              Position         <audioValue>   Position ramp input
    in   num              Num              <audioValue>  default=4   Sets the number of windows, 1 to 4
    in   mode             Mode             <audioValue>  default=0  choices=Fast|Short|Repeat|Split|Fix|Stretch   Sets how the windows are sized and played, 0 to 5
    in   offset           Offset           <audioValue>  default=0   Shifts the window boundaries along the ramp
    in   mult-1           Mult 1           <audioValue>  [hidden]  default=1   Sets the rate multiplier for window 1, 1 is normal and 2 plays it twice
    in   mult-2           Mult 2           <audioValue>  [hidden]  default=1   Sets the rate multiplier for window 2, 1 is normal and 2 plays it twice
    in   mult-3           Mult 3           <audioValue>  [hidden]  default=1   Sets the rate multiplier for window 3, 1 is normal and 2 plays it twice
    in   mult-4           Mult 4           <audioValue>  [hidden]  default=1   Sets the rate multiplier for window 4, 1 is normal and 2 plays it twice
    in   mute-1           Mute 1           <audioValue>  [hidden]  default=1   Enables output 1, off mutes it
    in   mute-2           Mute 2           <audioValue>  [hidden]  default=1   Enables output 2, off mutes it
    in   mute-3           Mute 3           <audioValue>  [hidden]  default=1   Enables output 3, off mutes it
    in   mute-4           Mute 4           <audioValue>  [hidden]  default=1   Enables output 4, off mutes it
    out  out-1            Position 1       <audio>   Outputs the ramp for window 1
    out  out-2            Position 2       <audio>   Outputs the ramp for window 2
    out  out-3            Position 3       <audio>   Outputs the ramp for window 3
    out  out-4            Position 4       <audio>   Outputs the ramp for window 4
mono_subdiv  "Subdiv" / "Subdivision"  x8  [Sequencing]  (minimised)
    Divides a position ramp into a number of steps, outputting a ramp for each step and the current step number
    in   pos              Position         <audioValue>   Position ramp input
    in   steps            Steps            <audioValue>  default=8   Sets the number of steps per cycle
    in   update           Update           <audioValue>  default=0  choices=Free|Step|Reset   Sets when a new step count takes effect
    in   silent           Silent           <audioValue>  default=0  choices=Hold|Silent   Mutes the module while on, the Step output reads -1 while muted
    out  out              Ramp             <audio>   Per step position ramp
    out  step             Step             <audio>   Outputs the step number, -1 in silent mode
mono_gates  "Gates" / "Position To Gates"  x16  [Sequencing]  (minimised)
    Turns a position ramp into a train of evenly spaced gates, with Number setting how many and Gate Time how long each stays on
    in   pos              Position         <audioValue>   Position ramp input
    in   number           Number           <audioValue>  default=8   Sets the number of gates per cycle
    in   gate-time        Gate Time        <audioValue>  default=0.5   Sets how long each gate stays on as a fraction of its slot, 0.5 is half
    out  out              Out              <audio>   Gate train
mono_gateseq  "Gate Seq" / "Gate Sequencer"  x32  [Sequencing]
    A sixteen step gate sequencer driven by a position ramp, each step can be on or off and Steps sets the loop length
    in   pos              Position         <audioValue>   Position ramp input, connect a Position Driver or Sync output here to drive the sequencer
    in   gate-time        Gate Time        <audioValue>  default=0.5   Sets how long each gate stays on as a fraction of the step, 0.5 is half
    in   steps            Steps            <audioValue>  default=8   Sets the number of active steps, 1 to 16
    in   step-1           Step 1           <audioValue>   Turns step 1 on or off
    in   step-2           Step 2           <audioValue>   Turns step 2 on or off
    in   step-3           Step 3           <audioValue>   Turns step 3 on or off
    in   step-4           Step 4           <audioValue>   Turns step 4 on or off
    in   step-5           Step 5           <audioValue>   Turns step 5 on or off
    in   step-6           Step 6           <audioValue>   Turns step 6 on or off
    in   step-7           Step 7           <audioValue>   Turns step 7 on or off
    in   step-8           Step 8           <audioValue>   Turns step 8 on or off
    in   step-9           Step 9           <audioValue>  [hidden]   Turns step 9 on or off
    in   step-10          Step 10          <audioValue>  [hidden]   Turns step 10 on or off
    in   step-11          Step 11          <audioValue>  [hidden]   Turns step 11 on or off
    in   step-12          Step 12          <audioValue>  [hidden]   Turns step 12 on or off
    in   step-13          Step 13          <audioValue>  [hidden]   Turns step 13 on or off
    in   step-14          Step 14          <audioValue>  [hidden]   Turns step 14 on or off
    in   step-15          Step 15          <audioValue>  [hidden]   Turns step 15 on or off
    in   step-16          Step 16          <audioValue>  [hidden]   Turns step 16 on or off
    out  out              Out              <audio>   Gate sequence
mono_pitchseq  "Pitch Seq" / "Pitch Sequencer"  x32  [Sequencing]
    A sixteen step pitch sequencer driven by a position ramp, each step holds a pitch and Steps sets the loop length. A step at 0 holds the pitch of the step before it and gives no gate
    in   pos              Position         <audioValue>   Position ramp input, connect a Position Driver or Sync output here to drive the sequencer
    in   gate-time        Gate Time        <audioValue>  default=0.5   Sets how long each gate stays on as a fraction of the step, 0.5 is half
    in   steps            Steps            <audioValue>  default=8   Sets the number of active steps, 1 to 16
    in   step-1           Step 1           <audioValue>   Sets the pitch of step 1
    in   step-2           Step 2           <audioValue>   Sets the pitch of step 2
    in   step-3           Step 3           <audioValue>   Sets the pitch of step 3
    in   step-4           Step 4           <audioValue>   Sets the pitch of step 4
    in   step-5           Step 5           <audioValue>   Sets the pitch of step 5
    in   step-6           Step 6           <audioValue>   Sets the pitch of step 6
    in   step-7           Step 7           <audioValue>   Sets the pitch of step 7
    in   step-8           Step 8           <audioValue>   Sets the pitch of step 8
    in   step-9           Step 9           <audioValue>  [hidden]   Sets the pitch of step 9
    in   step-10          Step 10          <audioValue>  [hidden]   Sets the pitch of step 10
    in   step-11          Step 11          <audioValue>  [hidden]   Sets the pitch of step 11
    in   step-12          Step 12          <audioValue>  [hidden]   Sets the pitch of step 12
    in   step-13          Step 13          <audioValue>  [hidden]   Sets the pitch of step 13
    in   step-14          Step 14          <audioValue>  [hidden]   Sets the pitch of step 14
    in   step-15          Step 15          <audioValue>  [hidden]   Sets the pitch of step 15
    in   step-16          Step 16          <audioValue>  [hidden]   Sets the pitch of step 16
    out  pitch            Pitch            <audio>   Outputs the pitch of the current step
    out  gate             Gate             <audio>   Outputs a gate on each step
mono_euclidean  "Euclid" / "Euclidean Seq"  x16  [Sequencing]
    Spreads a number of hits as evenly as possible across a number of steps, Offset rotates the pattern
    in   pos              Position         <audioValue>   Position ramp input, connect a Position Driver or Sync output here to drive the sequencer
    in   hits             Hits             <audioValue>  default=3   Sets the number of hits in the pattern
    in   steps            Steps            <audioValue>  default=8   Sets the number of steps in the pattern
    in   offset           Offset           <audioValue>  default=0   Rotates the pattern by a number of steps
    out  gate             Gate             <audio>   Outputs a gate on each hit
    out  pos-out          Pos              <audio>   Per step position ramp
    out  hold             Hold             <audio>   Outputs a gate held from one hit until the next
mono_multirandom  "Multi Rand" / "Multi Random"  x8  [Generators]  (minimised)
    A random modulation source with four modes: 0 smooth wander, 1 glide between values, 2 chaotic, 3 stepped sample and hold
    in   freq             Frequency        <audioValue>  default=1   Sets the rate of the random changes in Hz
    in   mode             Mode             <audioValue>  default=0  choices=Walk|Smooth|Chaos|S&H   Sets the random mode: 0 smooth wander, 1 glide, 2 chaotic, 3 stepped
    out  out              Out              <audio>   Random signal
mono_pitchquant  "Pitch Quant" / "Pitch Quantiser"  x8  [Pitch]  (minimised)
    Snaps an incoming pitch to the nearest note of a scale, with Key setting the root note and 8 scales to choose from
    in   pitch            Pitch            <audioValue>   Pitch input, on the standard scale where 0.1 is one octave
    in   key              Key              <audioValue>  default=0  choices=C|C#|D|D#|E|F|F#|G|G#|A|A#|B   Sets the root note of the scale
    in   scale            Scale            <audioValue>  default=0  choices=Chromatic|Major|Minor|Penta Maj|Penta Min|Blues|Dorian|Whole Tone   Selects the scale, 0 to 7
    out  out              Pitch            <audio>   Outputs the quantised pitch
mono_sineosc  "Sine Osc" / "Sine Oscillator"  x24  [Generators]
    A sine wave oscillator with FM, phase offset and feedback. The Position output is the oscillator's phase as a ramp, for building other shapes
    in   freq             Frequency        <audioValue>  default=440   Sets the frequency of the oscillator in Hz
    in   ratio            Ratio            <audioValue>  default=1   Multiplies the frequency, 2 is an octave up and 0.5 an octave down
    in   reset            Reset            <audioValue>   Rising edge restarts the wave from the start of its cycle
    in   fm               FM               <audioValue>   FM input, modulates the frequency, a signal of 1 shifts the wave a whole cycle
    in   phase            Phase            <audioValue>  [hidden]   Sets the starting point of the wave in cycles, 0.25 turns a sine into a cosine
    in   feedback         Feedback         <audioValue>  default=0   Sets how much of the output is fed back into the FM input, adding harmonics towards a saw
    out  out              Out              <audio>   Sine wave output, -1 to 1
    out  position         Position         <audio>   Outputs the oscillator's phase as a ramp from -1 to 1, including any FM, for driving shapers
mono_trishape  "Tri Shape" / "Triangle Shaper"  x16  [Shaping]  (minimised)
    Turns a position ramp into a triangle wave, Duty sets where the peak is, 0.5 is in the middle
    in   in               Position         <audioValue>   Position ramp input, 0 to 1
    in   duty             Duty             <audioValue>  default=0.5   Sets the position of the peak, 0.5 is a symmetrical triangle
    out  out              Out              <audio>   Triangle wave output
mono_sin  "Sine" / "Sine"  x16  [Shaping]  (minimised)
    Outputs the sine of the input, a ramp rising from 0 to 6.28 gives one full cycle of a sine wave
    in   in               In               <audioValue>   Signal input, 6.28 is one full cycle
    out  out              Out              <audio>   Sine of the input, -1 to 1
mono_cos  "Cosine" / "Cosine"  x16  [Shaping]  (minimised)
    Outputs the cosine of the input, the same shape as Sine but a quarter of a cycle ahead
    in   in               In               <audioValue>   Signal input, 6.28 is one full cycle
    out  out              Out              <audio>   Cosine of the input, -1 to 1
mono_tan  "Tan" / "Tangent"  x12  [Shaping]  (minimised)
    Outputs the tangent of the input, a very steep curve for aggressive waveshaping, limited to plus or minus 64
    in   in               In               <audioValue>   Signal input, 6.28 is one full cycle
    out  out              Out              <audio>   Tangent of the input, limited to plus or minus 64
mono_asin  "Asin" / "Arc Sine"  x12  [Shaping]  (minimised)
    The reverse of Sine, give it a value from -1 to 1 and it outputs the angle that would produce it
    in   in               In               <audioValue>   Value input, -1 to 1
    out  out              Out              <audio>   Outputs the angle, -1.57 to 1.57
mono_acos  "Acos" / "Arc Cosine"  x12  [Shaping]  (minimised)
    The reverse of Cosine, give it a value from -1 to 1 and it outputs the angle that would produce it
    in   in               In               <audioValue>   Value input, -1 to 1
    out  out              Out              <audio>   Outputs the angle, 0 to 3.14
mono_atan  "Atan" / "Arc Tangent"  x12  [Shaping]  (minimised)
    The reverse of Tangent, squashes any input smoothly into plus or minus 1.57, which also makes it a gentle saturator
    in   in               In               <audioValue>   Signal input
    out  out              Out              <audio>   Outputs the angle, -1.57 to 1.57
mono_sineshape  "Sine Shape" / "Sine Shaper"  x12  [Shaping]  (minimised)
    A smooth sine saturator, Drive 1 is a gentle rounding and higher values push the signal towards a square wave
    in   in               In               <audioValue>   Signal input
    in   drive            Drive            <audioValue>  default=1   Sets the drive, 1 is a gentle rounding and higher is harder
    out  out              Out              <audio>   Shaped signal
mono_sinefold  "Sine Fold" / "Sine Fold"  x12  [Shaping]  (minimised)
    A sine wavefolder, Amount sets how many times the signal folds, higher is brighter and buzzier
    in   in               In               <audioValue>   Signal input
    in   amount           Amt              <audioValue>  default=1   Sets the fold amount, higher gives more folds and more harmonics
    out  out              Out              <audio>   Folded signal
mono_audiomseg  "MSEG Shaper" / "MSEG Shaper"  x16  [Shaping]
    Uses one of the sixteen drawn envelopes as a lookup table, Position reads across the shape from 0 to 1 and Out gives the value there. Edit the curve on the box
    in   position         Position         <audioValue>  default=0   Sets the read position across the envelope, 0 to 1
    in   envelope-select  Env Select       <audioValue>  default=0   Selects which of the sixteen envelopes to read, 0 to 15
    in   interpolation    Interpol         <audioValue>  default=2  choices=None|Linear|Cubic|Spline   Sets the interpolation mode used when reading the lookup table: 0 none, 1 linear, 2 cubic, 3 spline
    out  out              Out              <audio>   Outputs the envelope value at the read position
mono_freq2pitch  "F2P" / "Freq To Pitch"  x12  [Pitch]  (minimised)
    Converts a frequency in Hz to the standard pitch scale, 0 to 1 over 120 semitones where 0.1 is one octave
    in   in               Frequency        <audioValue>   Frequency in Hz
    out  out              Out              <audio>   Outputs the pitch, 0.1 per octave
mono_pitch2freq  "P2F" / "Pitch To Freq"  x12  [Pitch]  (minimised)
    Converts the standard pitch scale to a frequency in Hz, 0 to 1 over 120 semitones where 0.1 is one octave
    in   in               Pitch            <audioValue>   Pitch input, on the standard scale where 0.1 is one octave
    out  out              Out              <audio>   Frequency in Hz
mono_oscillator  "Osc" / "Oscillator"  x24  [Generators]
    A clean multi waveform oscillator with FM, feedback, phase reset, pulse width and the wavetable's phase distortion modes, running at twice the sample rate. Waveform 0 sine, 1 triangle, 2 saw, 3 pulse
    in   freq             Frequency        <audioValue>  default=440   Sets the frequency of the oscillator in Hz
    in   reset            Reset            <audioValue>   Rising edge restarts the wave from the start of its cycle
    in   fm               FM               <audioValue>   FM input, modulates the frequency, a signal of 1 shifts the wave a whole cycle
    in   feedback         Feedback         <audioValue>   Sets how much of the output is fed back into the FM input, adding edge and harmonics
    in   waveform         Waveform         <audioValue>  default=0  choices=Sine|Triangle|Saw|Pulse   Selects the waveform: 0 sine, 1 triangle, 2 saw, 3 pulse
    in   width            Pulse Width      <audioValue>  default=0.5   Sets the width of the pulse wave, 0.5 is a square wave, 0 and 1 are silent
    in   dist-mode        Distort Mode     <audioValue>  default=0  choices=Off|Bend+|Bend-|Asymmetrical|Sync|Formant|Fold|Map|Fractal|Harmonic|Crush|Noise|Jitter|Chorus   Selects the phase distortion applied to the wave: Bend, Asymmetrical, Sync, Formant, Fold, Map, Fractal, Harmonic, Crush, Noise, Jitter or Chorus
    in   dist-amount      Dist Amount      <audioValue>  default=0.5   Sets how much the phase distortion is applied, 0 leaves the wave unchanged
    out  out              Out              <audio>   Oscillator output
mono_onepolefilter  "1-Pole Filter" / "1-Pole Filter"  x24  [Filters]  (minimised)
    A gentle 6 dB per octave filter with no resonance, with both low pass and high pass outputs
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=1000   Sets the cutoff frequency of the filter in Hz
    out  lp               LP               <audio>   Low pass output
    out  hp               HP               <audio>   High pass output
mono_twopolefilter  "2-Pole Filter" / "2-Pole Filter"  x24  [Filters]
    A 12 dB per octave resonant filter with low pass, band pass, high pass and notch outputs all available at once
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=1000   Sets the cutoff frequency of the filter in Hz
    in   q                Resonance        <audioValue>  default=0.1   Sets the resonance, 0 is none and 1 is a sharp peak at the cutoff
    out  lp               LP               <audio>   Low pass output
    out  bp               BP               <audio>   Band pass output
    out  hp               HP               <audio>   High pass output
    out  notch            Notch            <audio>   Notch output
mono_fourpolefilter  "4-Pole Filter" / "4-Pole Filter"  x24  [Filters]
    A classic 24 dB per octave ladder filter, the bass drops as resonance rises and at 1 it self oscillates. Every slope is available as an output
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=1000   Sets the cutoff frequency of the filter in Hz
    in   resonance        Resonance        <audioValue>  default=0   Sets the resonance, at 1 the filter self oscillates
    out  lp4              4-Pole LP        <audio>   Four pole low pass output, the steepest slope at 24 dB per octave
    out  lp3              3-Pole LP        <audio>   Three pole low pass output, 18 dB per octave
    out  lp2              2-Pole LP        <audio>   Two pole low pass output, 12 dB per octave
    out  lp1              1-Pole LP        <audio>   One pole low pass output, the gentlest slope at 6 dB per octave
    out  lp0              0-Pole LP        <audio>   Outputs the signal before any filtering but with the resonance added
    out  bp4              4-Pole BP        <audio>   Four pole band pass output, a narrow band around the cutoff
    out  bp2              2-Pole BP        <audio>   Two pole band pass output, a wider band around the cutoff
    out  hp4              4-Pole HP        <audio>   Four pole high pass output, 24 dB per octave
mono_fourpolenonlinear  "4-Pole NL" / "4-Pole Non-linear"  x6  [Filters]
    A ladder filter with saturation inside the feedback loop for a growling resonance, plus a built in high pass that can be mixed in. Every slope is an output
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=440   Sets the cutoff frequency of the filter in Hz
    in   resonance        Resonance        <audioValue>  default=0.2   Sets the resonance of the filter
    in   saturation       Saturation       <audioValue>  default=0   Sets the amount of saturation inside the filter, for a dirtier, growling resonance
    in   hp-freq          HP Freq          <audioValue>  [hidden]  default=20   Sets the cutoff frequency of the built in high pass filter in Hz
    in   hp-level         HP Lvl           <audioValue>  [hidden]  default=0   Sets how much of the high pass filter is blended into the output
    out  lp4              4-Pole LP        <audio>   Four pole low pass output, the steepest slope at 24 dB per octave
    out  lp3              3-Pole LP        <audio>  [hidden]   Three pole low pass output, 18 dB per octave
    out  lp2              2-Pole LP        <audio>   Two pole low pass output, 12 dB per octave
    out  lp1              1-Pole LP        <audio>  [hidden]   One pole low pass output, the gentlest slope at 6 dB per octave
    out  lp0              0-Pole LP        <audio>  [hidden]   Outputs the signal before any filtering but with the resonance added
    out  bp4              4-Pole BP        <audio>   Four pole band pass output, a narrow band around the cutoff
    out  bp2              2-Pole BP        <audio>  [hidden]   Two pole band pass output, a wider band around the cutoff
    out  hp4              4-Pole HP        <audio>   Four pole high pass output, 24 dB per octave
mono_lfo  "LFO" / "LFO"  x24  [Modulation]
    A multi waveform LFO with FM, feedback and pulse width. Waveform 0 sine, 1 triangle, 2 saw, 3 pulse, Out is -1 to 1 and Uni is 0 to 1. Sync locks the rate to the host tempo, and the phase too while Reset is unwired
    in   freq             Frequency        <audioValue>  default=1   Sets the rate in Hz, or in cycles per bar when Sync is on (1 is one cycle per bar)
    in   reset            Reset            <audioValue>   Rising edge restarts the wave from the start of its cycle
    in   fm               FM               <audioValue>   FM input, modulates the rate of the LFO
    in   feedback         Feedback         <audioValue>   Sets how much of the output is fed back into the FM input, making the shape less regular
    in   waveform         Waveform         <audioValue>  default=0  choices=Sine|Triangle|Saw|Pulse   Selects the waveform: 0 sine, 1 triangle, 2 saw, 3 pulse
    in   width            Width            <audioValue>  default=0.5   Sets the width of the pulse wave, 0.5 is a square wave
    in   sync             Sync             <audioValue>  default=1  choices=Free|Sync   Host sync on/off, when on Frequency is read as cycles per bar. With Reset unwired the phase follows the song position too, with Reset wired only the rate is synced
    out  out              Out              <audio>   LFO output, -1 to 1
    out  uni              Unipolar         <audio>   LFO output scaled to 0 to 1
mono_envelope  "Envelope" / "Envelope"  x24  [Modulation]
    An ADSR envelope with a curve control for each stage and velocity from the gate level. Attack, Decay and Release are set in seconds
    in   gate             Gate             <audioValue>   Note gate, on while above 0. Its level on the rise is used as the velocity
    in   attack           Attack           <audioValue>  default=0.001   Sets the attack time in seconds
    in   decay            Decay            <audioValue>  default=0.2   Sets the decay time in seconds
    in   sustain          Sustain          <audioValue>  default=0.7   Sets the level the envelope holds at while the gate is on
    in   release          Release          <audioValue>  default=0.2   Sets the release time in seconds
    in   attack_curve     Atk Curve        <audioValue>  [hidden]  default=-0.5   Bends the attack: 0 is a straight line, below 0 starts fast and eases in, above 0 starts slow
    in   decay_curve      Dec Curve        <audioValue>  [hidden]  default=-0.5   Bends the decay: 0 is a straight line, below 0 starts fast and eases in, above 0 starts slow
    in   release_curve    Rel Curve        <audioValue>  [hidden]  default=-0.5   Bends the release: 0 is a straight line, below 0 starts fast and eases in, above 0 starts slow
    in   vel_sense        Vel Sense        <audioValue>  [hidden]  default=0   Sets how much the gate level scales the envelope, 0 ignores velocity and 1 applies it fully
    in   vel_curve        Vel Curve        <audioValue>  [hidden]  default=-0.5   Bends the velocity response: 0 is a straight line, below 0 lifts soft notes, above 0 holds them back
    out  out              Out              <audio>   Envelope output
mono_audiomsegenv  "MSEG Env" / "MSEG Envelope"  x32  [Modulation]
    Plays one of the sixteen drawn envelopes as a one shot each time the gate is triggered, with an attack and release around it and velocity from the gate level. Edit the curve on the box
    in   gate             Gate             <audioValue>  default=0   Trigger and sustain gate, the envelope restarts when it rises from 0 and its level is used as the velocity
    in   envelope-select  Env Select       <audioValue>  default=0   Selects which of the sixteen envelopes to play, 0 to 15
    in   time             Time             <audioValue>  default=1   Sets how long the sweep through the envelope takes in seconds
    in   attack           Attack           <audioValue>  default=0.001   Sets the attack time in seconds
    in   release          Release          <audioValue>  default=0.1   Sets the release time in seconds, the time to fade to silence after the gate ends
    in   velocity-sensitivity Velocity Sensitivity <audioValue>  default=0   Sets how much velocity affects the sustain level, 0 ignores velocity and 1 follows it fully
    out  out              Out              <audio>   Envelope output
    out  position         Position         <audio>   Outputs the sweep position through the envelope, 0 to 1, held at 1 when finished
fx_junochorus  "Chorus" / "Synth Chorus"  x1  [Effects]
    A classic dual BBD style stereo chorus for thickening and widening sounds, with a rate control and a dry/wet mix
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   mix              Mix              <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   freq             Frequency        <audioValue>  default=0.513   Sets the rate of the chorus in Hz
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_shimmer  "Shimmer" / "Shimmer"  x1  [Reverb]
    A pitch shifted reverb that adds a rising, sparkling octave to the tail. Every internal control is available as an input
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   mix              Mix              <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   ratio            Ratio            <audioValue>  default=2   Sets the pitch shift ratio fed back into the tail, 2 is an octave up
    in   tone             Tone             <audioValue>  default=1452   Sets the overall tone of the reverb in Hz
    in   roomsize         Room             <audioValue>  default=119   Sets the size of the reverb space
    in   damp             Damping          <audioValue>  default=7   Sets how quickly the high frequencies fade from the tail
    in   decay            Decay            <audioValue>  default=54   Sets how long the reverb tail lasts
    in   bandwidth        Bandwidth        <audioValue>  default=27.8   Sets the high frequency cut on the way into the reverb
    in   shimmer          Shimmer          <audioValue>  default=39   Sets how much of the pitch shifted signal is fed back into the tail
    in   sat              Saturation       <audioValue>  default=0.68   Sets the amount of saturation in the reverb tail
    in   gain             Gain             <audioValue>  default=0.34   Sets the output level of the reverb
    in   hs-freq          Hi Shelf Freq    <audioValue>  default=3364   Sets the frequency of the high shelf EQ in Hz
    in   hs-gain          Hi Shelf Gain    <audioValue>  default=0.1   Sets the boost or cut of the high shelf EQ
    in   hs-width         Hi Shelf Width   <audioValue>  default=0.26   Sets the width of the high shelf EQ
    in   hpf-freq         HPF              <audioValue>  default=147.1   Sets the frequency of the high pass filter on the reverb in Hz
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_distortion  "Dist" / "Distortion"  x1  [Effects]
    A stereo waveshaping distortion, with Depth setting the drive and Mix blending the distorted signal against the dry one
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   depth            Depth            <audioValue>  default=0.5   Sets the amount of drive
    in   mix              Mix              <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_phaser  "Phaser" / "Phaser"  x1  [Effects]
    A stereo phaser with feedback for deeper notches and a stereo spread control that offsets the left and right sweeps for a wider effect
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   mix              Mix              <audioValue>  default=0.7   Sets the blend between the dry and wet signal
    in   freq             Frequency        <audioValue>  default=0.05   Sets the rate of the phaser sweep in Hz
    in   feedback         Feedback         <audioValue>  default=0.65   Sets the feedback amount, higher gives deeper, more resonant notches
    in   spread           Spread           <audioValue>  default=0.8   Sets the stereo spread, offsetting the left and right sweeps for a wider effect
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_flanger  "Flanger" / "Flanger"  x1  [Effects]
    A stereo flanger with feedback for a stronger, more metallic sweep and damping to keep the top end of the feedback from getting harsh
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   mix              Mix              <audioValue>  default=0.7   Sets the blend between the dry and wet signal
    in   freq             Frequency        <audioValue>  default=0.1   Sets the rate of the flanger sweep in Hz
    in   feedback         Feedback         <audioValue>  default=0.75   Sets the feedback amount, higher gives a stronger, more metallic sweep
    in   damping          Damp             <audioValue>  default=0.7   Sets how much the high frequencies are softened in the feedback path
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_echo  "Echo" / "Echo"  x1  [Effects]
    A stereo delay with a reverb tail on the repeats, with separate controls for the delay mix, the reverb depth, the time and the feedback
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   delay-mix        Mix              <audioValue>  default=0.5   Sets the blend between the dry signal and the delay
    in   reverb-depth     Reverb Depth     <audioValue>  default=0.2   Sets the amount of reverb on the repeats
    in   delay-time       Delay Time       <audioValue>  default=0.2   Sets the delay time in seconds
    in   feedback         Feedback         <audioValue>  default=0.4   Sets the feedback amount, higher gives more repeats
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_vintagechamber  "Chamber" / "Vintage Chamber"  x1  [Reverb]
    A vintage style chamber reverb, dense and plate like. Size and Damp are at the preset when set to 0.5
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   size             Size             <audioValue>  default=0.5   Sets the room size, 0.5 is the preset, 0 is half the size and 1 is double
    in   decay            Decay            <audioValue>  default=0.56   Sets how long the reverb tail lasts
    in   damping          Damp             <audioValue>  default=0.5   Sets the brightness of the tail, 0.5 is the preset, higher is darker and lower is brighter
    in   low-cut          Low Cut          <audioValue>  default=0.2616   Sets the high pass filter inside the reverb, removing low end from the tail
    in   modulation       Mod              <audioValue>  default=0.8   Sets the amount of modulation in the tail, for a richer, less metallic sound
    in   dry-wet          Dry/Wet          <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   pre-delay        Pre Dly          <audioValue>  default=0   Sets the pre delay before the reverb starts
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_vintageplate  "Plate" / "Vintage Plate"  x1  [Reverb]
    A vintage style plate reverb, bright and metallic. Size and Damp are at the preset when set to 0.5
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   size             Size             <audioValue>  default=0.5   Sets the room size, 0.5 is the preset, 0 is half the size and 1 is double
    in   decay            Decay            <audioValue>  default=0.33   Sets how long the reverb tail lasts
    in   damping          Damp             <audioValue>  default=0.5   Sets the brightness of the tail, 0.5 is the preset, higher is darker and lower is brighter
    in   low-cut          Low Cut          <audioValue>  default=0.2637   Sets the high pass filter inside the reverb, removing low end from the tail
    in   modulation       Mod              <audioValue>  default=0.8238   Sets the amount of modulation in the tail, for a richer, less metallic sound
    in   dry-wet          Dry/Wet          <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   pre-delay        Pre Dly          <audioValue>  default=0   Sets the pre delay before the reverb starts
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_vintagehall  "Hall" / "Vintage Hall"  x1  [Reverb]
    A vintage style hall reverb, long and diffuse. Size and Damp are at the preset when set to 0.5
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   size             Size             <audioValue>  default=0.5   Sets the room size, 0.5 is the preset, 0 is half the size and 1 is double
    in   decay            Decay            <audioValue>  default=0.15   Sets how long the reverb tail lasts
    in   damping          Damp             <audioValue>  default=0.5   Sets the brightness of the tail, 0.5 is the preset, higher is darker and lower is brighter
    in   low-cut          Low Cut          <audioValue>  default=0   Sets the high pass filter inside the reverb, removing low end from the tail
    in   modulation       Mod              <audioValue>  default=0.5   Sets the amount of modulation in the tail, for a richer, less metallic sound
    in   dry-wet          Dry/Wet          <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   pre-delay        Pre Dly          <audioValue>  default=0   Sets the pre delay before the reverb starts
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_vintageroom  "Room" / "Vintage Room"  x1  [Reverb]
    A vintage style room reverb, short and tight. Size and Damp are at the preset when set to 0.5
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   size             Size             <audioValue>  default=0.5   Sets the room size, 0.5 is the preset, 0 is half the size and 1 is double
    in   decay            Decay            <audioValue>  default=0   Sets how long the reverb tail lasts
    in   damping          Damp             <audioValue>  default=0.5   Sets the brightness of the tail, 0.5 is the preset, higher is darker and lower is brighter
    in   low-cut          Low Cut          <audioValue>  default=0.2616   Sets the high pass filter inside the reverb, removing low end from the tail
    in   modulation       Mod              <audioValue>  default=0.8   Sets the amount of modulation in the tail, for a richer, less metallic sound
    in   dry-wet          Dry/Wet          <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   pre-delay        Pre Dly          <audioValue>  default=0   Sets the pre delay before the reverb starts
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_texture  "Texture" / "Texture"  x1  [Reverb]
    A reverb with a very small internal space that gives a smeared, ambient wash rather than a room. Size and Damp are at the preset when set to 0.5
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   size             Size             <audioValue>  default=0.5   Sets the room size, 0.5 is the preset, 0 is half the size and 1 is double
    in   decay            Decay            <audioValue>  default=0.3268   Sets how long the reverb tail lasts
    in   damping          Damp             <audioValue>  default=0.5   Sets the brightness of the tail, 0.5 is the preset, higher is darker and lower is brighter
    in   low-cut          Low Cut          <audioValue>  default=0.2616   Sets the high pass filter inside the reverb, removing low end from the tail
    in   modulation       Mod              <audioValue>  default=0.8   Sets the amount of modulation in the tail, for a richer, less metallic sound
    in   dry-wet          Dry/Wet          <audioValue>  default=0.5   Sets the blend between the dry and wet signal
    in   pre-delay        Pre Dly          <audioValue>  default=0   Sets the pre delay before the reverb starts
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_brokenreverb  "Broken Verb" / "Broken Reverb"  x1  [Reverb]
    An unstable reverb, Amount fades the reverb in up to 0.5 and then adds jitter and drift for broken, warbling tails
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   amount           Amount           <audioValue>  default=0.5   Sets the effect, wet up to 0.5 then adds jitter and drift above that
    in   decay            Decay            <audioValue>  default=40   Sets the decay time in samples
    in   damping          Damp             <audioValue>  default=0.5   Sets how much the high frequencies are softened in the feedback, higher is darker
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
fx_fetcomp  "FET Comp" / "FET Compressor"  x3  [Dynamics]
    A FET style feedback compressor with a choice of detector mode and slope, and automatic makeup gain
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   attack           Attack           <audioValue>  default=0.001   Sets the attack time in seconds, 0 to 0.4
    in   release          Release          <audioValue>  default=0.028   Sets the release time in seconds, 0 to 0.4
    in   threshold        Thresh           <audioValue>  default=0   Sets the threshold in dB, -48 to 0
    in   ratio            Ratio            <audioValue>  default=7   Sets the compression ratio, 1 to 64
    in   knee             Knee             <audioValue>  default=4   Sets the knee width in dB, 0 to 48, wider is a softer onset
    in   idle             Idle             <audioValue>  [hidden]  default=0.4   Sets the gain reduction applied even when the signal is below the threshold
    in   det-mode         Det Mode         <audioValue>  [hidden]  default=0  choices=Peak|RMS   Selects how the detector measures the signal level
    in   det-tau          Det Tau          <audioValue>  [hidden]  default=0.001   Sets the detector response time in seconds, 0 to 0.04
    in   slope-mode       Slope            <audioValue>  [hidden]  default=0  choices=Standard|Aggressive|Compensated|Squared   Selects the slope mode of the compression curve
    in   makeup-ref       Makeup Ref       <audioValue>  [hidden]  default=-12   Sets the reference level for the automatic makeup gain in dB, -48 to 0
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
    out  gr               Reduction        <audio>   Outputs the amount of gain reduction being applied
    out  meter            Meter            <audio>  [hidden]   Outputs the detector level
    out  compensate       Comp             <audio>  [hidden]   Outputs the makeup gain being applied
fx_squashcomp  "Squash" / "Squash Comp"  x1  [Dynamics]
    An upward compressor that lifts quiet sounds, with an optional multiband mode and a downward clamp for loud peaks
    in   in-l             In L             <audio>   Left input
    in   in-r             In R             <audio>   Right input
    in   depth            Depth            <audioValue>  default=0.926588   Sets how much the quiet parts are lifted, 0 is bypass
    in   release          Release          <audioValue>  default=0.1   Sets the release time in seconds, 0.01 to 0.4
    in   style            Style            <audioValue>  default=0.5   Sets the style, 0 is single band and 1 is multiband
    in   hardness         Hard             <audioValue>  default=0   Sets how hard the upward compression curve is
    in   down-amt         Down             <audioValue>  default=0   Sets how much the loud peaks are clamped down
    in   down-thr         Down Thr         <audioValue>  default=-24   Sets the threshold for the downward clamp in dB, -60 to 0
    in   dry-wet          Dry/Wet          <audioValue>  default=1   Sets the blend between the dry and wet signal
    out  out-l            Out L            <audio>   Left output
    out  out-r            Out R            <audio>   Right output
    out  meter            Meter            <audio>   Outputs the upward gain being applied, 1 is no lift
fx_sixpolenotch  "Notch" / "6-Pole Notch"  x2  [Filters]
    A steep six pole notch filter that cuts a gap at the set frequency, Feedback makes the notch deeper and narrower for a stronger effect
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=440   Sets the centre frequency of the notch in Hz
    in   feedback         Feedback         <audioValue>  default=0.2   Sets the feedback amount, higher gives a deeper, narrower notch
    out  out              Out              <audio>   Notched output
fx_comb  "Comb" / "Comb Filter"  x2  [Filters]
    A comb filter tuned in Hz that rings at a musical pitch, Feedback sets how long it rings
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=440   Sets the pitch of the comb in Hz, patch Pitch To Freq to play it from notes
    in   feedback         Feedback         <audioValue>  default=0.2   Sets the feedback amount, higher rings for longer
    out  out              Out              <audio>   Combed output
fx_lofifilter  "Lo-Fi" / "Lo-Fi Filter"  x2  [Filters]
    A deliberately rough resonant filter with a gritty, lo-fi character, for tones with some dirt rather than clean sweeps
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=440   Sets the cutoff frequency of the filter in Hz
    in   resonance        Resonance        <audioValue>  default=0.2   Sets the resonance of the filter
    out  out              Out              <audio>   Filtered output
fx_vowelfilter  "Vowel" / "Vowel Filter"  x2  [Filters]
    A formant filter that sweeps through vowel shapes, giving anything you put through it a vocal, talking quality
    in   in               In               <audio>   Signal input
    in   vowel            Vowel            <audioValue>  default=0.5   Sweeps through the vowel shapes
    in   resonance        Resonance        <audioValue>  default=0.2   Sets the resonance, higher gives a stronger, more vocal sound
    out  out              Out              <audio>   Formant output
fx_freqshifter  "Freq Shift" / "Frequency Shifter"  x2  [Filters]
    Shifts every frequency in the signal up or down by the same amount in Hz, so harmonics fall out of tune for metallic, dissonant sounds
    in   in               In               <audio>   Signal input
    in   freq             Frequency        <audioValue>  default=440   Sets the base frequency in Hz
    in   shift            Shift            <audioValue>  default=0.2   Sets the amount of frequency shift
    out  out              Out              <audio>   Shifted output
mono_pitchdetect  "Pitch Detect" / "Pitch Detector"  x16  [Pitch Correction]
    Tracks the pitch of a single voice and outputs it in Hz, with a lock signal that shows when a pitch has been found
    in   in               In               <audio>   Signal to track, a single voice works best
    in   decim            Decimation       <audioValue>  [hidden]  default=2   Sets how much the signal is thinned out before the search, 1 to 4. Higher uses less CPU but tracks less precisely. Bitstream method only
    in   lock-thresh      Lock Threshold   <audioValue>  [hidden]  default=0.88   Sets how closely the signal must repeat to lock onto a pitch, 0 to 1. Bitstream method only
    in   gate             Gate             <audioValue>  [hidden]  default=0.005   Sets the input level below which nothing is tracked
    in   win-search       Search Window    <audioValue>  [hidden]  default=600   Sets how many samples are compared when searching for a new pitch. Bitstream method only
    in   preview-samples  Preview Samples  <audioValue>  [hidden]  default=32   Sets how many samples are compared in the quick first check of each possible pitch. Bitstream method only
    in   preview-thresh   Preview Threshold <audioValue>  [hidden]  default=0.1   Sets how well a possible pitch must match in the quick check to be tested in full, 0 to 1. Bitstream method only
    in   track-smooth     Track Smoothing  <audioValue>  [hidden]  default=0.97   Sets how quickly a locked pitch follows the input, 1 jumps straight to each new reading
    in   method           Method           <audioValue>  [hidden]  default=1  choices=Bitstream|YIN   Chooses how the pitch is found: Bitstream is the original, rougher tracker and YIN is more accurate and locks faster
    out  freq             Frequency        <audio>   Outputs the detected pitch in Hz, 0 when nothing is tracked
    out  locked           Locked           <audio>   Outputs 1 while a pitch is locked and 0 while searching
mono_period  "Period" / "Period"  x16  [Pitch Correction]  (minimised)
    Turns a frequency in Hz into its period in samples, for setting the Circular Buffer. Holds the last period below 20 Hz
    in   freq             Frequency        <audioValue>   Frequency in Hz
    out  out              Out              <audio>   Outputs the period in samples
mono_plldetect  "PLL Detect" / "PLL Detector"  x4  [Pitch Correction]
    Follows the pitch of a single voice with a loop that locks onto it. Rougher than the Pitch Detector: it slides, overshoots and can lock onto the wrong harmonic
    in   in               In               <audio>   Signal to track, low pass it first to keep the loop on the lowest note
    in   speed            Speed            <audioValue>  default=0.5   Sets how quickly the loop follows the input, 0 to 1. Low drags behind and high jitters
    in   centre           Centre           <audioValue>  default=220   Sets the pitch in Hz the loop starts from and rests near
    in   range            Range            <audioValue>  default=2   Sets how far the loop can move from Centre, in octaves either way
    out  freq             Frequency        <audio>   Outputs the tracked pitch in Hz, holding the last reading when the input stops
    out  locked           Locked           <audio>   Outputs 1 while the loop is locked and 0 while it is searching
    out  period           Period           <audio>   Outputs the tracked period in samples, for the Circular Buffer
    out  osc              Osc              <audio>   Outputs the loop's own sine wave, which follows the input
mono_zerocross  "Zero Cross" / "Zero Cross Detector"  x4  [Pitch Correction]
    Tracks the pitch of a single voice by timing the gaps between its zero crossings. Very rough: harmonics and noise make it jump
    in   in               In               <audio>   Signal to track, filter it first to keep out harmonics and rumble
    in   hysteresis       Hysteresis       <audioValue>  default=0.1   Sets how far the signal must swing back before a new crossing counts, 0 to 1. At 0 harmonics count as extra crossings
    in   average          Average          <audioValue>  default=4   Sets how many periods are averaged, 1 to 16. 1 is the most jittery
    out  freq             Frequency        <audio>   Outputs the tracked pitch in Hz, holding the last reading when the input stops
    out  locked           Locked           <audio>   Outputs 1 while the crossings come at a steady rate and 0 otherwise
    out  period           Period           <audio>   Outputs the tracked period in samples, for the Circular Buffer
mono_pitchquantizer  "Quantizer" / "Pitch Quantizer"  x16  [Pitch Correction]
    Works out how far the input is from the nearest note of the scale and outputs the correction in cents. The note and timing settings follow the plugin's own controls until wired
    in   pitch            Pitch            <audioValue>   Input pitch as a MIDI note number with fractions, 60 is middle C
    in   root             Root             <audioValue>  default=0   Shifts the scale by whole notes, 0 keeps C as the first note
    in   enable-c         Enable C         <audioValue>  [hidden]   Corrects notes near C when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-c-sharp   Enable C#        <audioValue>  [hidden]   Corrects notes near C# when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-d         Enable D         <audioValue>  [hidden]   Corrects notes near D when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-d-sharp   Enable D#        <audioValue>  [hidden]   Corrects notes near D# when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-e         Enable E         <audioValue>  [hidden]   Corrects notes near E when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-f         Enable F         <audioValue>  [hidden]   Corrects notes near F when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-f-sharp   Enable F#        <audioValue>  [hidden]   Corrects notes near F# when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-g         Enable G         <audioValue>  [hidden]   Corrects notes near G when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-g-sharp   Enable G#        <audioValue>  [hidden]   Corrects notes near G# when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-a         Enable A         <audioValue>  [hidden]   Corrects notes near A when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-a-sharp   Enable A#        <audioValue>  [hidden]   Corrects notes near A# when 1 and leaves them alone when 0. Follows the plugin until wired
    in   enable-b         Enable B         <audioValue>  [hidden]   Corrects notes near B when 1 and leaves them alone when 0. Follows the plugin until wired
    in   include-c        Include C        <audioValue>  [hidden]   Puts C in the scale when 1. Follows the plugin's scale until wired
    in   include-c-sharp  Include C#       <audioValue>  [hidden]   Puts C# in the scale when 1. Follows the plugin's scale until wired
    in   include-d        Include D        <audioValue>  [hidden]   Puts D in the scale when 1. Follows the plugin's scale until wired
    in   include-d-sharp  Include D#       <audioValue>  [hidden]   Puts D# in the scale when 1. Follows the plugin's scale until wired
    in   include-e        Include E        <audioValue>  [hidden]   Puts E in the scale when 1. Follows the plugin's scale until wired
    in   include-f        Include F        <audioValue>  [hidden]   Puts F in the scale when 1. Follows the plugin's scale until wired
    in   include-f-sharp  Include F#       <audioValue>  [hidden]   Puts F# in the scale when 1. Follows the plugin's scale until wired
    in   include-g        Include G        <audioValue>  [hidden]   Puts G in the scale when 1. Follows the plugin's scale until wired
    in   include-g-sharp  Include G#       <audioValue>  [hidden]   Puts G# in the scale when 1. Follows the plugin's scale until wired
    in   include-a        Include A        <audioValue>  [hidden]   Puts A in the scale when 1. Follows the plugin's scale until wired
    in   include-a-sharp  Include A#       <audioValue>  [hidden]   Puts A# in the scale when 1. Follows the plugin's scale until wired
    in   include-b        Include B        <audioValue>  [hidden]   Puts B in the scale when 1. Follows the plugin's scale until wired
    in   tune-c           Tune C           <audioValue>  [hidden]   Fine tunes the C target in cents, -100 to 100. Follows the plugin until wired
    in   tune-c-sharp     Tune C#          <audioValue>  [hidden]   Fine tunes the C# target in cents, -100 to 100. Follows the plugin until wired
    in   tune-d           Tune D           <audioValue>  [hidden]   Fine tunes the D target in cents, -100 to 100. Follows the plugin until wired
    in   tune-d-sharp     Tune D#          <audioValue>  [hidden]   Fine tunes the D# target in cents, -100 to 100. Follows the plugin until wired
    in   tune-e           Tune E           <audioValue>  [hidden]   Fine tunes the E target in cents, -100 to 100. Follows the plugin until wired
    in   tune-f           Tune F           <audioValue>  [hidden]   Fine tunes the F target in cents, -100 to 100. Follows the plugin until wired
    in   tune-f-sharp     Tune F#          <audioValue>  [hidden]   Fine tunes the F# target in cents, -100 to 100. Follows the plugin until wired
    in   tune-g           Tune G           <audioValue>  [hidden]   Fine tunes the G target in cents, -100 to 100. Follows the plugin until wired
    in   tune-g-sharp     Tune G#          <audioValue>  [hidden]   Fine tunes the G# target in cents, -100 to 100. Follows the plugin until wired
    in   tune-a           Tune A           <audioValue>  [hidden]   Fine tunes the A target in cents, -100 to 100. Follows the plugin until wired
    in   tune-a-sharp     Tune A#          <audioValue>  [hidden]   Fine tunes the A# target in cents, -100 to 100. Follows the plugin until wired
    in   tune-b           Tune B           <audioValue>  [hidden]   Fine tunes the B target in cents, -100 to 100. Follows the plugin until wired
    in   humanize         Humanize         <audioValue>  [hidden]   Sets how much long held notes are loosened, 0 to 1. Follows the plugin's Humanize knob until wired
    in   locked           Locked           <audioValue>   Lock signal from the Pitch Detector. Humanize only builds up on a note while this is 1
    in   humanize-onset   Onset Time       <audioValue>  [hidden]   Sets how long, in ms, a new note stays fully corrected before humanize starts. Follows the plugin until wired
    in   humanize-full    Full Time        <audioValue>  [hidden]   Sets how long, in ms, humanize takes to reach full strength on a held note. Follows the plugin until wired
    in   flex             Flex             <audioValue>  [hidden]   Narrows the correction to notes already close to their target, 0 corrects everything. Follows the plugin's Flex knob until wired
    in   hysteresis       Hysteresis       <audioValue>  [hidden]   Sets how far, in cents, the pitch must move past the halfway point before changing note. Follows the plugin until wired
    in   hold             Hold Time        <audioValue>  [hidden]   Sets how long, in ms, a note is held before the quantizer can change to another. Follows the plugin until wired
    in   min-improve      Min Improve      <audioValue>  [hidden]   Sets how much closer, in cents, a new note must be before changing to it. Follows the plugin until wired
    in   max-semitones    Max Correction   <audioValue>  [hidden]   Sets the largest correction in semitones. Follows the plugin until wired
    in   slide-sens       Slide Sensitivity <audioValue>  [hidden]   Sets how fast, in semitones per second, the pitch must move to count as a slide. Slides change note at once. Follows the plugin until wired
    in   flex-knee        Flex Knee        <audioValue>  [hidden]   Reserved: the soft edge of the Flex window is currently fixed at 10 cents
    out  correction       Correction       <audio>   Outputs the correction in cents, positive raises the pitch
    out  target-pitch     Target Pitch     <audio>   Outputs the corrected pitch as a MIDI note number
    out  target-note      Target Note      <audio>   Outputs the target note, 1 to 12 counting from C, 0 when nothing is tracked
    out  input-note       Input Note       <audio>   Outputs the note nearest the input, 1 to 12 counting from C, 0 when nothing is tracked
    out  humanize-mult    Humanize Mult    <audio>   Outputs the humanize amount on the current note, 1 at the start rising to 2 on long held notes
mono_pitchslew  "Pitch Slew" / "Pitch Slew"  x16  [Pitch Correction]
    Glides the correction towards its target at the retune time, from instant robotic jumps to slow natural correction
    in   in               Correction       <audioValue>   Correction in cents to glide towards
    in   retune           Retune Time      <audioValue>  default=20   Sets the glide time in ms, 0 is instant
    in   humanize-amount  Humanize         <audioValue>  default=0   Blends in a looser glide, 0 to 1. Patch the Pitch Quantizer's Humanize Mult here, less 1
    in   smooth-humanize  Smooth Humanize  <audioValue>  [hidden]  default=0   Slows the curved glide on long held notes, 0 to 1
    in   curve-mode       Curve Mode       <audioValue>  [hidden]  default=0   0 uses a plain glide, 1 uses the curved glide that drifts slowly near the target and catches up fast from far away
    in   deadband         Deadband         <audioValue>  [hidden]  default=2   Sets the range, in cents, where the curved glide only drifts slowly
    in   capture-in       Capture In       <audioValue>  [hidden]  default=110   Sets the distance, in cents, from which the curved glide moves at its fastest
    in   capture-full     Capture Full     <audioValue>  [hidden]  default=25   Sets the distance, in cents, up to which the curved glide moves at its slowest
    out  out              Out              <audio>   Outputs the glided correction in cents
mono_circularbuffer  "Circ Buffer" / "Circular Buffer"  x16  [Pitch Correction]
    Shifts the pitch of a stereo input by a number of cents with two read heads that swap smoothly once per period. Best for pitch correction, small detunes and shifting down: smooth and quick, and clean on breaths and consonants. Shifting up adds delay (up to about a third of a second at an octave) and sounds choppy, so use the PSOLA Shifter for big upward shifts. The voice character moves with the pitch. Layer a few for doubling and chorus
    in   in-l             In L             <audio>   Left channel to shift
    in   in-r             In R             <audio>   Right channel to shift. Both channels share the same heads, so a mono input stays mono
    in   cents            Cents            <audioValue>  default=0   Sets the pitch shift in cents, 100 is one semitone up
    in   period           Period           <audioValue>  default=441   Period of the input in samples, from the Period module. Sets how far the heads jump, 8 to 4096
    out  out-l            Out L            <audio>   Shifted left channel
    out  out-r            Out R            <audio>   Shifted right channel
mono_psolashifter  "PSOLA" / "PSOLA Shifter"  x8  [Pitch Correction]
    Shifts the pitch of a stereo input by a number of cents, rebuilding the sound one pitch period at a time, so the voice character can be moved separately with Formant. The delay stays short at any shift, so it suits octaves, harmonies and big jumps up or down. It needs a clear, steady pitch: consonants, breaths and fast note changes can sound rougher than the Circular Buffer (Fallback sets how these are handled). Uses more processing than the Circular Buffer
    in   in-l             In L             <audio>   Left channel to shift
    in   in-r             In R             <audio>   Right channel to shift. Both channels share the same grains, so a mono input stays mono
    in   cents            Cents            <audioValue>  default=0   Sets the pitch shift in cents, 100 is one semitone up, -2400 to 2400
    in   formant          Formant          <audioValue>  default=0   Shifts the voice character in cents without changing the pitch. Higher sounds smaller and brighter, -2400 to 2400
    in   period           Period           <audioValue>  default=441   Period of the input in samples, from the Period module, 8 to 4096. Sets the grain size
    in   lock             Lock             <audioValue>  default=1   Lock signal from the Pitch Detector. While it is 0 the last locked period is held and the grains blend into noise
    in   band-q           Band Q           <audioValue>  [hidden]  default=2   Sets how tightly the filter that finds each cycle is tuned, 0.5 to 10. Higher ignores overtones better but follows pitch changes more slowly
    in   mark-tol         Mark Tolerance   <audioValue>  [hidden]  default=0.25   Sets how far a cycle can land from where it is expected and still be used, as a fraction of the period, 0.05 to 0.5
    in   noise-grain      Fallback Grain   <audioValue>  [hidden]  default=25   Sets the grain length in ms used when the pitch is unclear (breaths, consonants, note changes), 10 to 80
    in   glide            Period Glide     <audioValue>  [hidden]  default=3   Sets how many ms the grain size takes to follow a new period, 0.1 to 50
    in   fallback         Fallback         <audioValue>  [hidden]  default=0   Sets how readily unpitched moments (consonants, breaths) switch to fallback grains, 0 never switches and keeps the formant throughout
    out  out-l            Out L            <audio>   Shifted left channel
    out  out-r            Out R            <audio>   Shifted right channel
    out  confidence       Confidence       <audio>   Outputs 1 while the period is steady and 0 at note starts and while unlocked, for fading to the Circular Buffer
mono_buffer  "Buffer" / "Buffer"  x1  [Pitch Correction]
    A long circular buffer replayed in windows of a set note length. Four voices replay each window at their own pitch shift, for stutters and repeats in key
    in   in-l             In L             <audio>   Left channel to record
    in   in-r             In R             <audio>   Right channel to record. Both channels share the same voices, so a mono input stays mono
    in   period           Period           <audioValue>  default=441   Period of the input in samples, from the Period module. Rounds each window to whole cycles so the loops join smoothly
    in   length           Length           <audioValue>  default=4  choices=1/64|1/32T|1/32|1/16T|1/16|1/8T|1/8|1/4T|1/4|1/2|Bar|2 Bars   Sets the window length as a note length at the song tempo, up to about 5 seconds
    in   sync             Sync             <audioValue>  default=1  choices=Free|Sync   Starts each window on the beat while the transport runs. Free starts a new one every Length
    in   freeze           Freeze           <audioValue>  default=0   Stops recording while 1, so every window replays the same audio
    in   cents-1          Cents 1          <audioValue>  default=0   Sets the pitch shift of voice 1 in cents, 100 is one semitone up
    in   cents-2          Cents 2          <audioValue>  default=0   Sets the pitch shift of voice 2 in cents, 100 is one semitone up
    in   cents-3          Cents 3          <audioValue>  default=0   Sets the pitch shift of voice 3 in cents, 100 is one semitone up
    in   cents-4          Cents 4          <audioValue>  default=0   Sets the pitch shift of voice 4 in cents, 100 is one semitone up
    in   reverse-1        Reverse 1        <audioValue>  [hidden]  default=0   Plays voice 1 backwards from the end of each window while 1
    in   reverse-2        Reverse 2        <audioValue>  [hidden]  default=0   Plays voice 2 backwards from the end of each window while 1
    in   reverse-3        Reverse 3        <audioValue>  [hidden]  default=0   Plays voice 3 backwards from the end of each window while 1
    in   reverse-4        Reverse 4        <audioValue>  [hidden]  default=0   Plays voice 4 backwards from the end of each window while 1
    out  out-1-l          Out 1 L          <audio>   Voice 1 left channel
    out  out-1-r          Out 1 R          <audio>   Voice 1 right channel
    out  out-2-l          Out 2 L          <audio>   Voice 2 left channel
    out  out-2-r          Out 2 R          <audio>   Voice 2 right channel
    out  out-3-l          Out 3 L          <audio>   Voice 3 left channel
    out  out-3-r          Out 3 R          <audio>   Voice 3 right channel
    out  out-4-l          Out 4 L          <audio>   Voice 4 left channel
    out  out-4-r          Out 4 R          <audio>   Voice 4 right channel
mono_tunemeters  "Meters" / "Tune Meters"  x1  [Pitch Correction]  (minimised)
    Drives the plugin's correction meter and pitch lights from the patch. Only one can be placed
    in   correction       Correction       <audioValue>   Correction in cents for the meter, -100 to 100
    in   note             Note             <audioValue>   Note to light on the keyboard, 1 to 12 counting from C, 0 for none
mono_sendbus  "Send" / "Send To Buss"  x64  [Busses]  (minimised)
    Sends the signal to one of 8 busses, for routing signals across the rack without wires. Several sends can share a buss and Receive From Buss outputs their sum
    in   in               In               <audioValue>   The signal to send to the buss
    in   bus              Buss             <audioValue>  BUSS-NAME   Sets which of the 8 busses the signal is sent to, the port accepts values between 0 and 7
mono_receivebus  "Receive" / "Receive From Buss"  x64  [Busses]  (minimised)
    Outputs the sum of every signal sent to one of the 8 busses, for picking up signals routed with Send To Buss
    in   bus              Buss             <audioValue>  BUSS-NAME   Sets which of the 8 busses is received, the port accepts values between 0 and 7
    out  out              Out              <audio>   Outputs the summed buss signal
mono_audiotovalue  "A2V" / "Audio To Value"  x64  [Outputs & Sections]  (minimised)
    Reads the audio signal at a set rate and outputs it as a value, for driving controls and displays
    in   in               In               <audio>   Signal to poll
    in   update-frequency Update Freq      <audioValue>  [hidden]  default=500   Sets how many times per second the input is read, in Hz, 0 or less holds the last value
    out  out              Out              <value>   Outputs the latest reading as a value
mono_meter  "Meter" / "Meter"  x64  [Outputs & Sections]  (minimised)
    Displays the level of an audio or value signal on the box, click the band to choose the meter style
    in   in               In               <audioValue>   Signal to display
mono_out  "Out" / "Output"  x32  [Outputs & Sections]  (minimised)
    The global stereo output of the patch, connect your final left and right signals here to send them to the plugin's outputs. Every Out in the patch is summed together
    in   in-l             In L             <audio>   Main output left
    in   in-r             In R             <audio>   Main output right
mono_sampledelay  "Smp Delay" / "Sample Delay"  x8  [Time & State]  (minimised)
    Delays the signal by an exact number of samples, for lining up parallel paths. The path through it is exactly the set number of samples long
    in   in               In               <audio>   Signal input
    in   samples          Samples          <audioValue>  default=1   Sets the path delay in samples, 1 to 1024
    out  out              Out              <audio>   Delayed output
```

## B.9 Complete example: Harmony.mode

The factory Harmony Mode, complete. It adds one in-key harmony voice (B.6.2) with an Interval menu, Blend, Formant, Tone and Space.

```xml
<?xml version="1.0" encoding="UTF-8"?>

<template selective-load="1">
  <PARAM id="autotune/gate" value="0.004999999888241291"/>
  <PARAM id="autotune/lockThresh" value="0.8799999952316284"/>
  <PARAM id="autotune/previewSamples" value="32.0"/>
  <PARAM id="autotune/previewThresh" value="0.1000000014901161"/>
  <PARAM id="autotune/hold_ms" value="1.0"/>
  <PARAM id="autotune/hysteresis_cents" value="1.0"/>
  <PARAM id="autotune/min_improve" value="0.0"/>
  <PARAM id="autotune/max_semitones" value="12.0"/>
  <PARAM id="autotune/slide_sensitivity" value="0.0"/>
  <PARAM id="autotune/flex_knee" value="10.0"/>
  <PARAM id="autotune/smooth_select" value="1.0"/>
  <PARAM id="autotune/smooth_deadband" value="2.0"/>
  <PARAM id="autotune/smooth_capture_in" value="110.0"/>
  <PARAM id="autotune/smooth_capture_full" value="25.0"/>
  <PARAM id="autotune/trackSmooth" value="0.97"/>
  <guiNodes>
    <guiNode nodeID="Editor Container" fast-load="1">
      <nodeXML>
        <View id="Editor Container" class="nomargin" display="contents" visible="0">
          <mono_input node-data="x=36,y=56,minimise=1" out-l="Audio_849298857436" out-r="Audio_849298857437"/>
          <mono_add node-data="x=164,y=132,minimise=1" in-a="Audio_849298857436"
                    in-b="Audio_849298857437" out="Audio_849298857438"/>
          <mono_mult node-data="x=164,y=212,minimise=1" in-a="Audio_849298857438"
                     in-b="0.5" out="Audio_849298857439"/>
          <mono_pitchdetect node-data="x=340,y=128" in="Audio_849298857439" freq="Audio_849298857440"
                          gate="Gate:target_value_849298857473"
                          track-smooth="Track_Smoothing:target_value_849298857477" locked="Audio_849298857441"
                          display-colour="Sky"/>
          <mono_freq2pitch node-data="x=568,y=128,minimise=1" in="Audio_849298857440" out="Audio_849298857442"/>
          <mono_mult node-data="x=568,y=200,minimise=1" in-a="Audio_849298857442"
                     in-b="120" out="Audio_849298857443"/>
          <mono_pitchquantizer node-data="x=700,y=128" pitch="Audio_849298857443" correction="Audio_849298857444"
                             locked="Audio_849298857441" target-note="Audio_849298857482"
                             input-note="Audio_849298857481" humanize-mult="Audio_849298857462"
                             display-colour="Lime"/>
          <mono_mult node-data="x=920,y=128,minimise=1" in-a="Audio_849298857444"
                     in-b="Audio_849298857453" out="Audio_849298857445"/>
          <mono_pitchslew node-data="x=1032,y=128" in="Audio_849298857445" retune="Audio_849298857464"
                        out="Audio_849298857446" humanize-amount="Audio_849298857463"
                        smooth-humanize="Smooth_Humanize:target_value_849298857465" curve-mode="Curve_Mode:target_value_849298857466"
                        deadband="Deadband:target_value_849298857467" capture-in="Capture_In:target_value_849298857468"
                        capture-full="Capture_Full:target_value_849298857469" display-colour="Amber"/>
          <mono_add node-data="x=1276,y=128,minimise=1" in-a="Audio_849298857446"
                    in-b="Detune:target_value_849298857470" out="Audio_849298857447"/>
          <mono_circularbuffer node-data="x=1408,y=48" in-l="Audio_849298857436" in-r="Audio_849298857437"
                             cents="Audio_849298857447" period="Audio_849298857448" out-l="Audio_849298857449"
                             out-r="Audio_849298857450" display-colour="Pink"/>
          <mono_period node-data="x=700,y=296,minimise=1" freq="Audio_849298857440"
                     out="Audio_849298857448"/>
          <mono_divide node-data="x=1084,y=392,minimise=1" in-a="Depth:target_value_849298857451"
                       in-b="100" out="Audio_849298857453"/>
          <mono_divide node-data="x=964,y=588,minimise=1" in-a="Speed:target_value_849298857454"
                       in-b="100" out="Audio_849298857456"/>
          <mono_mult node-data="x=1084,y=668,minimise=1" in-a="Audio_849298857456"
                     in-b="Audio_849298857456" out="Audio_849298857459"/>
          <mono_xfade node-data="x=1204,y=668,minimise=1" in-a="Speed_Max:target_value_849298857457"
                      pos="Audio_849298857459" in-b="Speed_Min:target_value_849298857458"
                      out="Audio_849298857460"/>
          <mono_sub node-data="x=1084,y=588,minimise=1" in-a="Audio_849298857462"
                    in-b="1" out="Audio_849298857463"/>
          <mono_xfade node-data="x=1324,y=588,minimise=1" in-a="Audio_849298857460"
                      pos="Audio_849298857463" in-b="Final_Speed:target_value_849298857461"
                      out="Audio_849298857464"/>
          <mono_mult node-data="x=656,y=876,minimise=1" in-a="Bypass:target_value_849298857478"
                     in-b="Audio_849298857441" out="Audio_849298857479"/>
          <mono_mult node-data="x=1308,y=816,minimise=1" in-a="Audio_849298857446"
                     in-b="Audio_849298857479" out="Audio_849298857480"/>
          <mono_xfade node-data="x=1136,y=876,minimise=1" in-a="Audio_849298857481"
                      pos="Pitch_Display:target_value_849298857483" in-b="Audio_849298857482"
                      out="Audio_849298857484"/>
          <mono_mult node-data="x=1308,y=908,minimise=1" in-a="Audio_849298857484"
                     in-b="Audio_849298857479" out="Audio_849298857485"/>
          <mono_tunemeters node-data="x=1468,y=864" correction="Audio_849298857480" note="Audio_849298857485"
                         display-colour="Violet"/>
          <PropertyControl node-data="x=164,y=340,minimise=1" id="Gate" display-colour="Sky"
                           visible="0" parameter="autotune/gate" control-type="slider" default="0.005"
                           property-variable="0.005" target-value="Gate:target_value_849298857473"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=164,y=440,minimise=1" id="Track Smoothing" display-colour="Sky"
                           visible="0" parameter="autotune/trackSmooth" control-type="slider"
                           default="0.97" property-variable="0.97" target-value="Track_Smoothing:target_value_849298857477"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=412,minimise=1" id="Depth" display-colour="Lime" dont-init-parameter="1"
                           visible="0" parameter="autotune/depth" control-type="slider"
                           default="100" property-variable="100" target-value="Depth:target_value_849298857451"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=508,minimise=1" id="Speed" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/speed" control-type="slider"
                           default="50" property-variable="50" target-value="Speed:target_value_849298857454"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=604,minimise=1" id="Speed Max" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/speed_max" control-type="slider"
                           default="430" property-variable="430" target-value="Speed_Max:target_value_849298857457"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=816,y=700,minimise=1" id="Speed Min" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/speed_min" control-type="slider"
                           default="20" property-variable="20" target-value="Speed_Min:target_value_849298857458"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1324,y=700,minimise=1" id="Final Speed" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/humanize_final_speed" control-type="slider"
                           default="800" property-variable="800" target-value="Final_Speed:target_value_849298857461"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=260,minimise=1" id="Smooth Humanize" display-colour="Amber" dont-init-parameter="1"
                           visible="0" parameter="autotune/smooth_humanize" control-type="slider"
                           default="0" property-variable="0" target-value="Smooth_Humanize:target_value_849298857465"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=356,minimise=1" id="Curve Mode" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_select" control-type="button"
                           default="0" property-variable="0" target-value="Curve_Mode:target_value_849298857466"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=452,minimise=1" id="Deadband" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_deadband" control-type="slider"
                           default="2" property-variable="2" target-value="Deadband:target_value_849298857467"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=548,minimise=1" id="Capture In" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_capture_in" control-type="slider"
                           default="110" property-variable="110" target-value="Capture_In:target_value_849298857468"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1480,y=644,minimise=1" id="Capture Full" display-colour="Amber"
                           visible="0" parameter="autotune/smooth_capture_full" control-type="slider"
                           default="25" property-variable="25" target-value="Capture_Full:target_value_849298857469"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1276,y=216,minimise=1" id="Detune" display-colour="Pink" dont-init-parameter="1"
                           visible="0" parameter="autotune/detune" control-type="slider"
                           default="0" property-variable="0" target-value="Detune:target_value_849298857470"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=512,y=856,minimise=1" id="Bypass" display-colour="Violet" dont-init-parameter="1"
                           visible="0" parameter="bypass_autotune" control-type="button"
                           default="1" property-variable="1" target-value="Bypass:target_value_849298857478"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=1028,y=896,minimise=1" id="Pitch Display" display-colour="Violet" dont-init-parameter="1"
                           visible="0" parameter="autotune/show_pitch" control-type="button"
                           default="1" property-variable="1" target-value="Pitch_Display:target_value_849298857483"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <mono_mult node-data="x=264,y=1240,minimise=1" in-a="Blend:target_value_850249801568" in-b="0.01" out="Audio_850249801569" display-colour="Lime"/>
          <mono_divide node-data="x=264,y=1336,minimise=1" in-a="Audio_849298857444" in-b="100" out="Audio_850249801577" display-colour="Lime"/>
          <mono_scanner node-data="x=264,y=1432" position="Interval:target_value_850249801567" in-0="3.5" in-1="-3.5" in-2="5.4" in-3="-5.4" in-4="6.6" in-5="-6.6" in-6="8.5" in-7="-8.5" out="Audio_850249801579" display-colour="Lime"/>
          <mono_sub node-data="x=264,y=1668,minimise=1" in-a="Interval:target_value_850249801567" in-b="8" out="Audio_850249801580" display-colour="Lime"/>
          <mono_greaterthan node-data="x=264,y=1764,minimise=1" in-a="Interval:target_value_850249801567" in-b="7.5" out="Audio_850249801582" display-colour="Lime"/>
          <mono_mult node-data="x=264,y=1860,minimise=1" in-a="Formant:target_value_850249801574" in-b="100" out="Audio_850249801584" display-colour="Lime"/>
          <mono_mult node-data="x=492,y=1240,minimise=1" in-a="Tone:target_value_850249801575" in-b="Tone:target_value_850249801575" out="Audio_850249801594" display-colour="Lime"/>
          <mono_range node-data="x=492,y=1336,minimise=1" in="Space:target_value_850249801576" low="0" high="0.5" out="Audio_850249801598" display-colour="Lime"/>
          <mono_range node-data="x=620,y=1240,minimise=1" in="Audio_850249801569" low="2" high="0" out="Audio_850249801570" display-colour="Lime"/>
          <mono_range node-data="x=620,y=1356,minimise=1" in="Audio_850249801569" low="0" high="2" out="Audio_850249801572" display-colour="Lime"/>
          <mono_add node-data="x=620,y=1472,minimise=1" in-a="Audio_849298857443" in-b="Audio_850249801577" out="Audio_850249801578" display-colour="Lime"/>
          <mono_scanner node-data="x=620,y=1568" position="Audio_850249801580" in-0="12" in-1="-12" out="Audio_850249801581" display-colour="Lime"/>
          <mono_range node-data="x=620,y=1804,minimise=1" in="Audio_850249801594" low="600" high="18000" out="Audio_850249801595" display-colour="Lime"/>
          <mono_min node-data="x=848,y=1240,minimise=1" in-a="1" in-b="Audio_850249801570" out="Audio_850249801571" display-colour="Lime"/>
          <mono_min node-data="x=848,y=1336,minimise=1" in-a="1" in-b="Audio_850249801572" out="Audio_850249801573" display-colour="Lime"/>
          <mono_xfade node-data="x=848,y=1432,minimise=1" in-a="Audio_850249801579" in-b="Audio_850249801581" pos="Audio_850249801582" out="Audio_850249801583" display-colour="Lime"/>
          <mono_add node-data="x=976,y=1240,minimise=1" in-a="Audio_850249801578" in-b="Audio_850249801583" out="Audio_850249801585" display-colour="Lime"/>
          <mono_mult node-data="x=976,y=1336,minimise=1" in-a="Audio_850249801583" in-b="100" out="Audio_850249801587" display-colour="Lime"/>
          <mono_mult node-data="x=976,y=1432,minimise=1" in-a="Audio_849298857449" in-b="Audio_850249801571" out="Audio_850249801601" display-colour="Lime"/>
          <mono_mult node-data="x=976,y=1528,minimise=1" in-a="Audio_849298857450" in-b="Audio_850249801571" out="Audio_850249801603" display-colour="Lime"/>
          <mono_pitchquantizer node-data="x=1104,y=1240" pitch="Audio_850249801585" locked="Audio_849298857441" flex="0" humanize="0" hold="60" hysteresis="30" correction="Audio_850249801586" display-colour="Lime"/>
          <mono_add node-data="x=1332,y=1240,minimise=1" in-a="Audio_850249801587" in-b="Audio_850249801586" out="Audio_850249801588" display-colour="Lime"/>
          <mono_pitchslew node-data="x=1460,y=1240" in="Audio_850249801588" retune="Audio_849298857464" humanize-amount="0" curve-mode="0" out="Audio_850249801589" display-colour="Lime"/>
          <mono_add node-data="x=1688,y=1240,minimise=1" in-a="Audio_849298857447" in-b="Audio_850249801589" out="Audio_850249801590" display-colour="Lime"/>
          <mono_psolashifter node-data="x=1816,y=1240" in-l="Audio_849298857439" cents="Audio_850249801590" formant="Audio_850249801584" period="Audio_849298857448" lock="Audio_849298857441" out-l="Audio_850249801591" display-colour="Lime"/>
          <mono_mult node-data="x=2044,y=1240,minimise=1" in-a="Audio_850249801591" in-b="Audio_850249801573" out="Audio_850249801593" display-colour="Lime"/>
          <mono_fourpolefilter node-data="x=2172,y=1240" in="Audio_850249801593" freq="Audio_850249801595" lp2="Audio_850249801596" display-colour="Lime"/>
          <mono_fourpolefilter node-data="x=2172,y=1456" in="Audio_850249801593" freq="Audio_850249801595" lp2="Audio_850249801597" display-colour="Lime"/>
          <fx_vintagechamber node-data="x=2400,y=1240" in-l="Audio_850249801596" in-r="Audio_850249801597" decay="0.56" dry-wet="Audio_850249801598" out-l="Audio_850249801599" out-r="Audio_850249801600" display-colour="Lime"/>
          <mono_add node-data="x=2628,y=1240,minimise=1" in-a="Audio_850249801601" in-b="Audio_850249801599" out="Audio_850249801602" display-colour="Lime"/>
          <mono_add node-data="x=2628,y=1336,minimise=1" in-a="Audio_850249801603" in-b="Audio_850249801600" out="Audio_850249801604" display-colour="Lime"/>
          <mono_out node-data="x=2756,y=1240,minimise=1" in-l="Audio_850249801602" in-r="Audio_850249801604" display-colour="Lime"/>
          <PropertyControl node-data="x=36,y=1240,minimise=1" id="Interval" display-colour="Lime"
                           visible="0" parameter="macro_select_61" control-type="menu" definitions="3RD UP [0] | 3RD DWN [1] | 4TH UP [2] | 4TH DWN [3] | 5TH UP [4] | 5TH DWN [5] | 6TH UP [6] | 6TH DWN [7] | OCT UP [8] | OCT DWN [9]"
                           default="0" property-variable="0" target-value="Interval:target_value_850249801567"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=36,y=1340,minimise=1" id="Blend" display-colour="Lime"
                           visible="0" parameter="macro_blend" control-type="slider"
                           default="50" property-variable="50" target-value="Blend:target_value_850249801568"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=36,y=1440,minimise=1" id="Formant" display-colour="Lime"
                           visible="0" parameter="macro_formant" control-type="slider"
                           default="0" property-variable="0" target-value="Formant:target_value_850249801574"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=36,y=1540,minimise=1" id="Tone" display-colour="Lime"
                           visible="0" parameter="macro_knob_63" control-type="slider"
                           default="0.8" property-variable="0.8" target-value="Tone:target_value_850249801575"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <PropertyControl node-data="x=36,y=1640,minimise=1" id="Space" display-colour="Lime"
                           visible="0" parameter="macro_knob_64" control-type="slider"
                           default="0.3" property-variable="0.3" target-value="Space:target_value_850249801576"
                           pos-x="25%" pos-y="25%" pos-width="50%" pos-height="50%"/>
          <Comment node-data="x=36,y=1150,w=900" text="Harmony: one harmony voice at an in key interval from the lead, with formant, tone and a chamber reverb"
                   display-colour="Lime"/>
          <Comment node-data="x=124,y=1056,w=360" text="The Pitch Detector finds the pitch of the voice"
                   display-colour="Mint"/>
          <Comment node-data="x=520,y=1056,w=360" text="the Quantizer works out how far it is from the nearest note in the key"
                   display-colour="Mint"/>
          <Comment node-data="x=944,y=1056,w=360" text="Pitch Slew glides the correction at the Speed setting"
                   display-colour="Mint"/>
          <Comment node-data="x=1408,y=1056,w=320" text="The Circular Buffer shifts both channels by that many cents"
                   display-colour="Mint"/>
          <Arrow node-data="x=216,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
          <Arrow node-data="x=612,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
          <Arrow node-data="x=1036,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
          <Arrow node-data="x=1500,y=1004,w=120,h=56" direction="Up" display-colour="Mint"/>
        </View>
      </nodeXML>
    </guiNode>
    <guiNode nodeID="Effect Controls" fast-load="1">
      <nodeXML>
        <View id="Effect Controls" class="nomargin" display="contents">
          <View id="Effect 1" class="nomargin" display="contents" pos-x="30.594%"
                pos-y="23.729%" pos-width="32.069%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Effect 1 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Effect 1 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_blend" shadow-enable="1" shadow-colour="FF06050C" glow-radius="9.00%"
                    glow-opacity="0.85" glow-distance="3.00%" glow-angle="0.5" tooltip="Blend: Fades from the tuned lead to the harmony, both at full in the centre"/>
            <ParameterLabel id="Effect 1 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_blend"
                            upper-case-label="1" text="BLEND" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
          <View id="Effect 2" class="nomargin" display="contents" pos-x="63.366%"
                pos-y="23.729%" pos-width="32.069%" pos-height="44.746%" view-aspect="1.0379">
            <View id="Effect 2 Carousel Background" class="nomargin" display="contents">
              <Rectangle id="Effect 2 Carousel Pill" pos-x="2%" pos-y="34.061%" pos-width="96%" pos-height="30%"
                         corner-radius="50%" fill="18000000"/>
            </View>
            <PropertyControl id="Effect 2 Carousel" class="nomargin" pos-x="12%" pos-y="40.061%"
                             pos-width="82%" pos-height="18%" label-height="125%"
                             control-type="carousel" parameter="macro_select_61" definitions="3RD UP [0] | 3RD DWN [1] | 4TH UP [2] | 4TH DWN [3] | 5TH UP [4] | 5TH DWN [5] | 6TH UP [6] | 6TH DWN [7] | OCT UP [8] | OCT DWN [9]"
                             carousel-button-position="end" carousel-button-style="chevrons"
                             wraps="1" horizontal-justification="left" label-font="NunitoExtraBold_ttf"
                             combo-background="00000000" combo-outline="00000000" combo-text="FF8376FF"
                             carousel-button-background="00000000" carousel-button-icon="B0FFFFFF"
                             tooltip="Interval: Sets the harmony note against the lead, snapped to the key and scale"/>
            <Text id="Effect 2 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                  pos-width="94.161%" pos-height="15.152%" text="INTERVAL" lookAndFeel="CustomLookAndFeel"
                  font-size="13" justification="centred" stretch="1" font="NunitoExtraBold_ttf"
                  label-text="FFFFFFFF" opacity="0.5"/>
          </View>
          <View id="Effect Type" class="nomargin" display="contents" pos-x="30.947%"
                pos-y="69.153%" pos-width="64.139%" pos-height="13.559%" view-aspect="6.8500">
            <View id="Effect Type Background" class="nomargin" display="contents" pos-x="27.0073%"
                  pos-y="0%" pos-width="52.1898%" pos-height="100%">
              <Rectangle id="Effect Type Pill" pos-x="6.569%" pos-y="7.500%" pos-width="86.861%"
                         pos-height="85.000%" corner-radius="50%" fill="FF242430"/>
            </View>
            <Text id="Effect Type Label" class="nomargin" pos-x="33.2117%" pos-y="25%"
                  pos-width="37.9562%" pos-height="50%" text="HARMONY" lookAndFeel="CustomLookAndFeel"
                  justification="centred" stretch="1" font="NunitoExtraBold_ttf"
                  label-text="80FFFFFF"/>
          </View>
        </View>
      </nodeXML>
    </guiNode>
    <guiNode nodeID="Tweak Controls" fast-load="1">
      <nodeXML>
        <View id="Tweak Controls" class="nomargin" display="contents">
          <View id="Tweak 1" class="nomargin" display="contents" pos-x="3.44%"
                pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Tweak 1 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Tweak 1 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_formant" shadow-enable="1" shadow-colour="FF06050C"
                    glow-radius="9.00%" glow-opacity="0.85" glow-distance="3.00%"
                    glow-angle="0.5" tooltip="Formant: Moves the voice character of the harmony up to two octaves either way, centre is none"/>
            <ParameterLabel id="Tweak 1 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_formant"
                            upper-case-label="1" text="FORMANT" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="1" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="-24" value-max="24" postfix=" st"/>
          </View>
          <View id="Tweak 2" class="nomargin" display="contents" pos-x="28.122%"
                pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Tweak 2 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Tweak 2 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_63" shadow-enable="1" shadow-colour="FF06050C"
                    glow-radius="9.00%" glow-opacity="0.85" glow-distance="3.00%"
                    glow-angle="0.5" tooltip="Tone: Darkens the harmony with a low pass filter, fully up is open"/>
            <ParameterLabel id="Tweak 2 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_63"
                            upper-case-label="1" text="TONE" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
          <View id="Tweak 3" class="nomargin" display="contents" pos-x="52.804%"
                pos-y="23.729%" pos-width="24.153%" pos-height="44.746%" view-aspect="1.0379">
            <SvgPath id="Tweak 3 Dots" class="nomargin" pos-x="0%" pos-y="0%" pos-width="100%"
                     pos-height="100%" svg-file="Knob_Dots_svg" stretch-mode="stretch-to-fit"
                     fill="FF6D6670" pass-mouse-clicks="1"/>
            <Slider id="Tweak 3 Knob" class="nomargin" slider-type="rotary-horizontal-vertical"
                    filmstrip="knob_2_orange_dark_png" num-filmstrip-images="128"
                    pos-x="13.504%" pos-y="6.061%" pos-width="72.993%" pos-height="75.758%"
                    padding="12.00%" slider-textbox="no-textbox" caption-size="0"
                    parameter="macro_knob_64" shadow-enable="1" shadow-colour="FF06050C" glow-radius="9.00%"
                    glow-opacity="0.85" glow-distance="3.00%" glow-angle="0.5" tooltip="Space: Adds a chamber reverb to the harmony to blend it with the lead"/>
            <ParameterLabel id="Tweak 3 Label" class="nomargin" pos-x="2.920%" pos-y="78.030%"
                            pos-width="94.161%" pos-height="15.152%" lookAndFeel="CustomLookAndFeel"
                            font-size="13" justification="centred" stretch="1" parameter="macro_knob_64"
                            upper-case-label="1" text="SPACE" font="NunitoExtraBold_ttf"
                            editable="1" decimal-places="0" label-highlight-background="FF170900"
                            label-caret="FF001E21" label-editing-background="48FFFFFF" opacity="0.5" value-min="0" value-max="100" postfix="%"/>
          </View>
        </View>
      </nodeXML>
    </guiNode>
  </guiNodes>
</template>
```

<!-- END OF TOYBOX-BUILDING -->
