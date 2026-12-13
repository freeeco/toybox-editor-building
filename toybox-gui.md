# Toybox GUI Building Reference

How to give a Toybox Audio plugin (Thump One, Buzz Zone, Mega Tune) a whole new look, or turn it into a new instrument or effect of your own design with its own front panel. The result is a single preset file: load it and the plugin's window changes to your GUI, with your sound behind it.

Two kinds of request fit here:

- **A reskin**: the plugin's own controls in a new layout, colours or style.
- **A new instrument or effect**: a sound built in the plugin's Editor (a patch, see `toybox-building.md`) with a front panel designed for it, for example "a vintage-style monosynth for Thump One" or "a four-voice harmoniser for Mega Tune with big friendly knobs".

## For AI assistants: read this first

- **Read the whole of this file before writing anything.** Its last line is `<!-- END OF TOYBOX-GUI -->`. If you can't see that line, your tool cut the file short: ask the user to download `toybox-gui.md` and attach it to the chat.
- **If you were given files rather than the link,** you need at least this guide, the plugin's template (`templates/gui/<Plugin> GUI Template.preset`) and, for a new instrument or effect, `toybox-building.md`. Ask the user for any that are missing rather than writing the template yourself. Section 9 lists every built-in image, filmstrip, SVG and font name, so no other file is needed for those.
- **Read these too:** `toybox-gui-library.md` (every GUI item and property; long, so read the sections for the items you use), `toybox-parameters.md` (the plugins' parameter ids) and, for a new instrument or effect, `toybox-building.md` (how to build the patch: section A and the plugin's own section). Each is at https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/<file name>.
- **What to deliver.** One complete preset file, `<Name>.preset`, written out in full with no `...` placeholders. If you can create downloadable files, deliver it as a file; otherwise give it as a single `xml` code block and tell the user to save it with that exact name.
- **Build from the template.** Start from `templates/gui/<Plugin> GUI Template.preset` and replace the `<!-- The front panel goes here -->` marker with your front panel (section 3). Learn the house style from `examples/gui/<Plugin> Root.xml`, the plugin's own GUI: copy its working control setups (knob plus label, menus, buttons) and restyle them.
- **No real brands.** Don't put another company's or product's name, logo or trademarked artwork on a GUI, and don't copy a real product's panel. A style ("1970s monosynth: wood end cheeks, black panel, cream lettering") is fine. Give the instrument a name of your own.
- **How the user loads it.** In the plugin, open the preset menu and choose **Manage Presets > Open Presets Folder**, put the file there and pick it from the preset menu (or use **Load Preset File...**).
- **Check it.** `tools/check_gui.py` checks a GUI preset for structure, required parts, parameter names and image names (Python 3: `python3 tools/check_gui.py --plugin thump-one "My Synth.preset"`). Run it if you can run code. Run through the Checklist (section 10) before answering.

---

## 1. How a custom GUI works

Every Toybox plugin draws its window from a tree of GUI items written in XML: `View` containers holding knobs (`Slider`), labels, buttons, shapes, images and so on. The top of the visible part is a View with `id="Root"`.

A preset can carry its own Root. When it loads, the plugin swaps its whole window contents for that Root. Things to know:

- The swap lasts until a preset without its own Root is loaded: then the plugin's standard GUI comes back. Mega Tune's Mode menu doesn't undo it (Modes load into the custom GUI, section 3).
- The player can open the Editor and keep editing the GUI; saving the preset saves the GUI with it.
- The window's size limits and the Editor page stay the same. Use the images, filmstrips, SVGs and fonts built into the plugin (section 9), draw with shapes, gradients, lines and text, or **embed your own files in the preset** (section 9a): a knob filmstrip, a panel graphic, a logo, an SVG or a text file.
- The GUI changes what's on screen. The sound comes from the plugin's engine and its patch; controls change the sound only through the parameters they are bound to.

## 2. The preset file

```xml
<?xml version="1.0" encoding="UTF-8"?>

<Parameters presetPath="" version="1.0.0">
  <PARAM id="..." value="..."/>                (the sound's parameter values)
  <Settings>
    <preset-settings system:edit_container_only="0.0" system:global_gui_modified="1.0"/>
  </Settings>
  <guiNodes>
    <guiNode nodeID="Root" fast-load="1">
      <nodeXML>
        <View id="Root" ...>                    (the whole GUI)
          ...
        </View>
      </nodeXML>
    </guiNode>
    <guiNode nodeID="Utility Strip" fast-load="1"> ... </guiNode>   (Thump One / Buzz Zone: the patch)
  </guiNodes>
</Parameters>
```

- The `Settings` line marks the preset as carrying a whole GUI, so loading a normal preset afterwards restores the standard one. Keep it exactly as shown.
- The Root guiNode comes first. guiNodes after it replace the item with the same `id` inside the new Root, which is how the patch is put in: for Thump One and Buzz Zone the patch lives in the `Utility Strip` View; for Mega Tune a Mode's three guiNodes (`Editor Container`, `Effect Controls`, `Tweak Controls`) go after the Root.
- The templates already have all of this. For Thump One and Buzz Zone they include the full list of `PARAM` lines from the plugin's init sound; change the values your sound needs (`toybox-building.md` C.2 / D.2). For Mega Tune, paste a Mode's 15 `PARAM` lines and its three guiNodes where the template says (from the Mode you build, or one in `examples/mega-tune/`).
- Format: UTF-8 without a byte order mark, CRLF line endings, plain ASCII only, `&` written `&amp;` and `<` written `&lt;` inside attribute values.

## 3. What the Root must contain

The template's Root is the plugin's own Root with the front panel (the View `id="Body"`) taken out. Keep the rest:

| Plugin | Keep as it is | Your front panel |
|---|---|---|
| Thump One, Buzz Zone | `Top Bar` (preset bar: preset menu, snapshots, settings) and `Keyboard` (the keyboard, the Utility Strip with the patch, and its tools) | a View `id="Body"` between them |
| Mega Tune | `Top Bar` and `Strip` (the Editor Container that holds the patch, and the Utility Strip) | a View `id="Body"` between them, which must contain a View `id="Effect Controls"` and a View `id="Tweak Controls"` |

- The parts you keep hold things the plugin finds by id (`Utility Strip`, `Editor Container`, the preset menu). You may restyle the Top Bar (colours, background), but keep every item in it that has a `parameter`, `container-id`, `container-ids` or a menu, with its attributes.
- **Mega Tune:** a Mode loads its five controls into `Effect Controls` (2 knobs) and `Tweak Controls` (3 knobs), so put those two Views where you want the Mode's controls to appear and give them room (copy their size from `examples/gui/Mega Tune Root.xml`). Add a Mode menu if the player should switch Modes: copy the `SubPresetMenu id="Mode Menu"` from the example Root. Your own knobs can also bind the Mode macros directly (section 6).
- Everything else in the factory Body (options pages, meters, the scale keyboard, the envelope editors) is optional: copy any part you want from `examples/gui/<Plugin> Root.xml`, with its logic items (`Evaluate`, `Trigger` and the like) and the values they use. Two parts are worth keeping in almost every GUI:
  - **Thump One / Buzz Zone:** the keyboard / panel view switch, so the player can switch the strip between the keyboard and the panels. What makes it work is the `ImageButton`'s `parameter="show_panels_view"`, its `value` and its `onClick="Reveal Utility Strip"`: keep those three. Restyle the rest to suit your design: the factory's coloured button belongs to the factory GUI, so give it plain keyboard images such as `Keyboard_Normal_png` / `Keyboard_Down_png` (Thump One) or `Keyboard_Normal_Dark_png` / `Keyboard_Down_Dark_png` (Buzz Zone), or embed a small keyboard icon of your own (section 9a), and drop the "KEYS / PANELS" caption if the icon says it.
  - **Mega Tune:** the Key and Scale menus copied as a block with the `Trigger` that fires `Set Scale` (the menus carry `menu-trigger="Set Scale"`); without the Trigger the menus don't update the correction.
- **Mega Tune and Modes:** the preset carries its Mode's three guiNodes, and you may restyle and move the controls inside `Effect Controls` and `Tweak Controls` there to suit your panel (their parameters, readouts and tooltips stay as the Mode has them). A different Mode loaded later brings its own, factory-styled controls, laid out for the factory panel: if your GUI has a Mode menu, give `Effect Controls` and `Tweak Controls` the factory sizes so any Mode fits; for a single-sound instrument, leave the Mode menu out.
- Keep ids unique where the plugin looks them up: one `Root`, one `Body`, one `Utility Strip`, one `Editor Container`, one `Effect Controls`, one `Tweak Controls`.

## 4. Layout

The layout works like CSS flexbox.

- **View** is a container. `flex-direction="row"` (default) or `"column"` lays its children out side by side or top to bottom. Each child takes a share of the space by `flex-grow` (default 1), limited by `min-width` / `max-width` / `min-height` / `max-height`. A fixed size has min and max equal.
- `display="contents"` makes a View a free canvas: its children are placed with `pos-x`, `pos-y`, `pos-width`, `pos-height`, each in pixels or `%` of the View. Most front panels are a flex frame (rows and columns of Views) with free-canvas Views inside for the knob groups.
- `display="tabbed"` shows one child at a time, chosen by `tab-selected` (a value); `tab-height="0"` hides the tab bar.
- `view-aspect="0.5"` (width / height) keeps a View's shape as the window resizes.
- `margin`, `padding`, `border`, `background-color` on Views; colours are ARGB hex (`FF1A191C`, first byte is opacity). Many factory Views set `margin="0" padding="0" border="0" background-color="00000000"`; a Style class `nomargin` does the same where the GUI defines it.
- The window is resizable and the Root fills it. Smallest sizes: Thump One and Buzz Zone 936 x 640, Mega Tune 842 x 753. Design at about 1170 x 865 (Thump One, Buzz Zone) or 1053 x 942 (Mega Tune), and use `%` sizes so everything scales.

Rules that save time (each one learned the hard way):

1. Flex items: use `flex-grow` plus `max-height`, never `min-height` with `flex-grow` (the min acts as a starting size and the item overgrows). Fixed items: min = max.
2. A fixed strip needs at least 4 px; draw thinner lines inside a 4 px View.
3. A Rectangle used as an outline needs `fill="00000000"` (the fill is white by default).
4. Anything stuck to a bottom or right edge gets its own fixed-size View in a flex row or column; `pos-*` can't say "100% minus 10 px".
5. Text that should scale with the window: `ArtisticText` or `Text` with `stretch="1"` (the font follows the box height).
6. Knob names: `ParameterLabel` bound to the knob's parameter, with `text` = the name, `upper-case-label="1"` and `editable="1"`, and without `hide-value` (it then draws nothing). It shows the name, and the value while the knob moves.
7. A Rectangle rounds all four corners. For one rounded side, put it in a View that ends at the square edge and let the Rectangle run past it: children are clipped to their parent.
8. Glows and shadows draw only inside an item's own bounds: give the item `padding` so the shape is smaller than the item, then use `glow-radius` (with `shadow-enable="1"` and `shadow-colour` for a solid shadow). Make `padding` at least `glow-radius` plus `glow-distance` (for example `padding="12%"` with `glow-radius="7%" glow-distance="2.5%"`), or the shadow is cut off. Padding shrinks what's drawn inside the item, so enlarge the item's `pos-width` / `pos-height` to match if the shape should stay the same size. `glow-opacity` multiplies the colour's own opacity, so on a light panel use a mostly opaque shadow colour (`E0` or more in the first byte, such as `E02B1C0E`); a pale one disappears. Or use a `DropShadow` item larger than the shape.
9. `linear-gradient(angle, ...)`: angle 0 runs top to bottom (0% at the top), 90 runs right to left.
10. Use `%` for radii, glows, line widths and positions so they scale; keep pixels for 1 px hairlines.
11. Rows of equal items placed in `%` (keys, steps, dots): `dont-snap-to-pixels="1"` on each, so the gaps stay even. Nowhere else.
12. Never let two semi-transparent shapes overlap by a pixel: the shared edge shows brighter. Abut them.
13. Space like a designer: things that belong together sit closer than things that don't, containers have more padding than the gaps between their contents, and one consistent label size (about 10 px capitals at the design size) reads best.

## 5. Controls

Bind a control to a plugin parameter with `parameter="<id>"` (ids in `toybox-parameters.md`, macros in section 6).

- **Knob**: `Slider` with `slider-type="rotary-horizontal-vertical"`, `slider-textbox="no-textbox"`, a filmstrip (`filmstrip="knob_2_red_png" num-filmstrip-images="128"`, names and frame counts in section 9) and `sensitivity="500"` for a fine feel. Without a filmstrip the look and feel draws the knob, coloured by `rotary-fill`, `rotary-outline` and `slider-thumb` (see `toybox-gui-library.md`, Slider). `Slider` also takes `image` with `image-mode="rotary"` (one image, rotated).
- **Fader**: `Slider` with `slider-type="linear-vertical"` or `"linear-horizontal"`.
- **Name and value**: `ParameterLabel` (rule 6), or `Text` for fixed lettering.
- **Switch**: `ImageButton` (images for each state) or `ToggleButton`; `TextButton` for a labelled button.
- **Menu**: `ComboBox` bound to a choice parameter, or `PopupMenu`. For a macro (`macro_select_N`), use a `PropertyControl` with `control-type="menu"` and `definitions` (the names), bound with `parameter="macro_select_N"`: a ComboBox has no names for a macro.
- **Readouts**: `ParameterLabel` shows a parameter's value; `value-min`, `value-max`, `value-round` and `value-text` (as in `toybox-building.md` B.5) turn a 0 to 1 macro into real units or names.
- **PropertyControl**: the Toybox all-in-one control (knob, menu, button or carousel with its own label). It's the quickest way to a tidy, labelled control: see `toybox-panels.md` section 11, the panels in `examples/panels/`, and the on/off and carousel blocks in `toybox-building.md` B.5.
- Give every control a `tooltip` in the form `Name: what it does`.

A factory knob with its label, from Thump One (inside a `display="contents"` View):

```xml
<Slider slider-type="rotary-horizontal-vertical" filmstrip="knob_2_red_png"
        num-filmstrip-images="128" pos-x="10%" pos-y="23%" pos-width="82%"
        pos-height="25.4%" slider-textbox="no-textbox" margin="0" padding="0" border="0"
        background-color="00000000" parameter="p1_punch" sensitivity="500"
        tooltip="Punch: Controls the amount of pitch modulation from the MSEG assigned to this control"/>
<ParameterLabel pos-x="11%" pos-y="51.4%" pos-width="81%" pos-height="6.4%" lookAndFeel="CustomLookAndFeel"
                margin="0" padding="0" border="0" background-color="00000000" justification="centred"
                stretch="1" editable="1" decimal-places="2" parameter="p1_punch" upper-case-label="1"
                text="PUNCH" font="NunitoBlack_ttf" opacity="0.5"/>
```

## 6. Connecting a front panel to a patch

A front panel control and a control inside the patch can share one parameter: both move together, and the patch control sets the sound.

- **Thump One and Buzz Zone:** use the free macros `macro_knob_1` to `macro_knob_32` (0 to 1), `macro_select_1` to `macro_select_32` (menus) and `macro_button_1` to `macro_button_32`. In the patch, give each control (a `PropertyControl` in the Utility Strip, `toybox-building.md` C.2 / D.2) `parameter="macro_knob_N"`; on the front panel, bind a knob to the same `macro_knob_N`. Use each macro once in the patch.
- **The plugin's own engine** (Thump One's kick engine, Buzz Zone's synth and sample engines): bind front panel knobs straight to the engine's parameters (`toybox-parameters.md`).
- **Mega Tune:** a Mode's five controls are `macro_knob_60` to `macro_knob_64` (and the matching `macro_select_6x` / `macro_button_6x`), plus `macro_blend`, `macro_formant` and `macro_shift` (`toybox-building.md` B.4). Front panel knobs bound to these drive the Mode's patch; the global controls (`autotune/depth`, `autotune/speed`, key, scale and the rest) are in `toybox-parameters.md`.

## 7. Building a new instrument or effect

1. Decide the controls, each with a name and range. Fewer, well-chosen controls usually make a better instrument than a copy of every knob a classic had, but there is no hard limit (32 knob macros per plugin).
2. Build the sound as a patch, following `toybox-building.md` (Thump One: section C, Buzz Zone: section D, Mega Tune: section B). Bind each patch control the front panel will show to a macro (section 6).
3. Design the front panel: group the controls the way the player thinks about them (sources, filter, envelope, output), headed sections, consistent knob sizes per rank (big for the main controls, smaller for the rest).
4. **Choose the knobs.** Knobs carry most of a GUI's character, so pick them for the look, not by default:
   - a built-in filmstrip (section 9, `examples/gui/filmstrips.png`) if one suits the design;
   - otherwise, if you can run code, a ready-made filmstrip from `examples/knobs/` (vintage black, brass and ivory, cream chicken-head, chrome skirt, soft-touch; see its README for sizes and the backgrounds each suits), downloaded and embedded in the preset (section 9a);
   - or, if you can run Blender's Python module, a knob rendered for this design (`tools/blender_knob.py`).
   Tell the user which you used. Without a way to run code, use a built-in filmstrip or a drawn knob (shapes under a `Blank_IconKnobV3` arc). A filmstrip you make needs frames **twice the size the knob is shown at** the design size, for high-resolution screens: a main knob shown about 130 px wide needs 260 to 300 px frames, a small one shown 80 px needs about 160 px. Smaller frames look pixelated on a Mac or a scaled Windows screen.
5. Put it together in the template: the front panel in place of the marker, the patch in its guiNode, the `PARAM` values for the sound. Add a `PARAM` line for every macro you use, with its starting value (the factory demo presets do), so the sound loads the same every time.
6. Check it (section 10 and `tools/check_gui.py`).

For Buzz Zone, a sound built entirely from the patch sets `<PARAM id="disable_engine" value="1.0"/>` (see `toybox-building.md` D.2).

## 8. Reskinning

Copy the Body from `examples/gui/<Plugin> Root.xml` into the template and restyle it: change colours, gradients, fonts and spacing, move groups around. Choose knobs that suit the new look, the same way as step 4 of section 7: a built-in filmstrip, one from `examples/knobs/`, or one rendered for the design. Keep every control's `parameter`, every logic item and every value they use, so everything keeps working. Restyling the Top Bar is optional (section 3).

## 9. Images, filmstrips, SVGs and fonts in each plugin

Only these resources exist; any other image name draws nothing. Names are written as here (the file name with `.` and spaces turned into `_`). Frame counts are those the plugins use.

`examples/gui/filmstrips.png` shows the first, middle and last frame of each knob filmstrip. The names don't always match the colours: the `orange_dark` knobs are purple and dark grey, and the `Blank_IconKnobV3` ones are plain arcs with a dot, for drawing your own knob body underneath.

### Thump One

**Filmstrips** (knob and switch images; `filmstrip` plus `num-filmstrip-images`):

- `Blank_IconKnobV3_2_bi_png`: 128 frames (Filmstrips)
- `Blank_IconKnobV3_2_png`: 128 frames (Filmstrips)
- `knob_2_red_png`: 128 frames (Filmstrips)
- `knob_4_bipolar_red_png`: 128 frames (Filmstrips)
- `knob_4_polar_red_png`: 128 frames (Filmstrips)

**Other images** (`background-image`, `image`, ImageButton states), by folder:

- Images/Background_Panels: `Bottom_Edge_png`, `Bottom_Left_Corner_png`, `Bottom_Right_Corner_png`, `Knob_Panel_png`, `Left_Macro_png`, `Lower_Left_Edge_No_Crease_png`, `Lower_Left_Edge_png`, `Lower_Panel_No_Crease_png`, `Lower_Panel_png`, `Lower_Right_Edge_No_Crease_png`, `Lower_Right_Edge_png`, `Middle_Left_Edge_No_Crease_png`, `Middle_Left_Edge_png`, `Middle_Macro_png`, `Middle_Panel_No_Crease_png`, `Middle_Panel_png`, `Middle_Right_Edge_No_Crease_png`, `Middle_Right_Edge_png`, `Right_Macro_png`, `Top_Bar_png`, `Top_Left_Corner_png`, `Top_Right_Corner_png`, `Upper_Left_Edge_png`, `Upper_Panel_png`, `Upper_Right_Edge_png`
- Images/Icons: `Icon_Speed_2_png`
- Images/Parts: `Bypass_Off_png`, `Bypass_On_png`, `Hamburger_Icon_png`, `Keyboard_Down_png`, `Keyboard_Normal_png`, `Kick_Title_Button_Down_png`, `Kick_Title_Button_Normal_png`, `Layer_Title_Button_Down_png`, `Layer_Title_Button_Normal_png`, `Logo_Button_Down_png`, `Logo_Button_Normal_png`, `Next_Button_Down_png`, `Next_Button_Normal_png`, `Next_Button_Over_png`, `Next_Preset_Down_png`, `Next_Preset_Normal_png`, `Next_Preset_Over_png`, `Operator_Bypass_Off_png`, `Operator_Bypass_On_png`, `Operator_Lozenge_Downwards_png`, `Operator_Lozenge_Left_png`, `Options_Down_png`, `Options_Normal_png`, `Previous_Button_Down_png`, `Previous_Button_Normal_png`, `Previous_Button_Over_png`, `Previous_Preset_Down_png`, `Previous_Preset_Normal_png`, `Previous_Preset_Over_png`, `Redo_Disabled_png`, `Redo_Down_png`, `Redo_Normal_png`, `Redo_Over_png`, `Sample_Title_Button_Down_png`, `Sample_Title_Button_Normal_png`, `Synth_Title_Button_Down_png`, `Synth_Title_Button_Normal_png`, `Undo_Disabled_png`, `Undo_Down_png`, `Undo_Normal_png`, `Undo_Over_png`, `Volume_Background_png`, `Volume_Handle_png`
- Resources/Cursors: `DrawingPencilCursor2x_png`, `DrawingPencilCursor_png`, `SliceFromEndCursor2x_png`, `SliceFromEndCursor_png`, `pencil2x_png`, `pencil_png`, `pencilblack2x_png`, `pencilblack_png`
- Resources/Filmstrips: `Algorithm_Icons_png`, `Effects_Icons_png`, `Filter_Icons_png`, `Sample_Filter_Icons_png`
- Resources/Icons: `AppIcon1024_png`, `SquareLogo1024px_png`
- Resources/Images: `Alpha_64_64_png`, `BypassOff_png`, `BypassOn_png`, `Check_Line_png`, `Check_Mark_png`, `Cross1_png`, `Decrement_Down_png`, `Decrement_Normal_png`, `Decrement_Over_png`, `Dice_Icon_png`, `Down_Arrow_Over_png`, `Down_Arrow_png`, `Drag_And_Drop_Icon_png`, `Glide_Icon_png`, `Increment_Down_png`, `Increment_Normal_png`, `Increment_Over_png`, `Invert_Button_Off_png`, `Invert_Button_On_png`, `Loop_Off_png`, `Loop_On_png`, `Lower_Buzz_icon_png`, `Lower_Detune2_Icon_png`, `Lower_Detune_Icon_png`, `Lower_FM_icon_png`, `Lower_Filter_icon_png`, `Lower_Harmony_Icon_png`, `Lower_Note_icon_png`, `Note_Icon_png`, `Preset_Next_Down_png`, `Preset_Next_Normal_png`, `Preset_Next_Over_png`, `Preset_Previous_Down_png`, `Preset_Previous_Normal_png`, `Preset_Previous_Over_png`, `Resize_Corner_png`, `Retrigger_Icon_Off_png`, `Retrigger_Icon_On_png`, `Tab_Down_png`, `Tab_Normal_png`, `Tab_Over_png`, `Title_Dice_Button_Down_png`, `Title_Dice_Button_Nomal_png`, `Title_Dice_Button_Over_png`, `detune5_png`

**SVG files** (`SvgPath` `svg-file`): `Icon_Attack_svg`, `Icon_Detune_svg`, `Icon_Dirt_svg`, `Icon_FM_svg`, `Icon_Glide_svg`, `Icon_Keyboard_svg`, `Icon_Note_svg`, `Icon_Release_svg`, `Icon_Speed_svg`, `Icon_Sub_svg`, `Icon_Waves_svg`, `Icon_Width_svg`, `Pencil_Down_svg`, `Pencil_Over_svg`, `Tickbox_Down_svg`, `Tickbox_Normal_svg`, `Tickbox_Over_svg`

**Fonts** (`font`, `label-font`): `DotMatrixBold_ttf`, `DotMatrix_ttf`, `FontAudio_ttf`, `LSANSDI_TTF`, `LSANSDO_TTF`, `LSANSD_TTF`, `LSANSI_TTF`, `LSANSO_TTF`, `LSANS_TTF`, `LTYPEBO_TTF`, `LTYPEB_TTF`, `LTYPEO_TTF`, `LTYPE_TTF`, `LcdDots_ttf`, `NunitoBlackItalic_ttf`, `NunitoBlack_ttf`, `NunitoBoldItalic_ttf`, `NunitoBold_ttf`, `NunitoExtraBoldItalic_ttf`, `NunitoExtraBold_ttf`, `NunitoExtraLightItalic_ttf`, `NunitoExtraLight_ttf`, `NunitoItalic_ttf`, `NunitoLightItalic_ttf`, `NunitoLight_ttf`, `NunitoMediumItalic_ttf`, `NunitoMedium_ttf`, `NunitoRegular_ttf`, `NunitoSemiBoldItalic_ttf`, `NunitoSemiBold_ttf`, `OpenSansBoldItalic_ttf`, `OpenSansBold_ttf`, `OpenSansItalic_ttf`, `OpenSansRegular_ttf`, `OpenSansSemiBoldItalic_ttf`, `OpenSansSemiBold_ttf`

### Buzz Zone

**Filmstrips** (knob and switch images; `filmstrip` plus `num-filmstrip-images`):

- `Alpha_64_64_png`: 1 frames (Images)
- `Blank_IconKnobV3_2_bi_png`: 128 frames (Filmstrips)
- `Blank_IconKnobV3_2_png`: 128 frames (Filmstrips)
- `Filter_Icons_png`: 16 frames (Filmstrips)
- `Sample_Filter_Icons_png`: 12 frames (Filmstrips)
- `knob_2_orange_dark_png`: 128 frames (Filmstrips)
- `knob_4_bipolar_orange_dark_png`: 128 frames (Filmstrips)
- `knob_4_polar_orange_dark_png`: 128 frames (Filmstrips)

**Other images** (`background-image`, `image`, ImageButton states), by folder:

- Images/Background_Panels_Dark_Mode: `Bottom_Edge_Dark_png`, `Bottom_Left_Corner_Dark_png`, `Bottom_Right_Corner_Dark_png`, `Knob_Panel_Dark_png`, `Left_Macro_Dark_png`, `Lower_Left_Edge_Dark_png`, `Lower_Left_Edge_No_Crease_Dark_png`, `Lower_Panel_Dark_png`, `Lower_Panel_No_Crease_Dark_png`, `Lower_Right_Edge_Dark_png`, `Lower_Right_Edge_No_Crease_Dark_png`, `Middle_Left_Edge_Dark_png`, `Middle_Left_Edge_No_Crease_Dark_png`, `Middle_Macro_Dark_png`, `Middle_Panel_Dark_png`, `Middle_Panel_No_Crease_Dark_png`, `Middle_Right_Edge_Dark_png`, `Middle_Right_Edge_No_Crease_Dark_png`, `Right_Macro_Dark_png`, `Top_Bar_Dark_png`, `Top_Left_Corner_Dark_png`, `Top_Right_Corner_Dark_png`, `Upper_Left_Edge_Dark_png`, `Upper_Panel_Dark_png`, `Upper_Right_Edge_Dark_png`
- Images/Icons_Dark: `Icon_Delay_Dark_png`, `Icon_Dist_Dark_png`, `Icon_Fold_Dark_png`, `Icon_Mod_Dark_png`, `Icon_Note_Dark_png`, `Icon_Release_Dark_png`, `Icon_Reverb_Dark_png`, `Icon_Speed_Dark_png`, `Icon_Width_Dark_png`
- Images/Parts: `Hamburger_Icon_png`, `Logo_Button_Down_png`, `Logo_Button_Normal_png`, `Next_Button_Down_png`, `Next_Button_Normal_png`, `Next_Button_Over_png`, `Next_Preset_Down_png`, `Next_Preset_Normal_png`, `Next_Preset_Over_png`, `Previous_Button_Down_png`, `Previous_Button_Normal_png`, `Previous_Button_Over_png`, `Previous_Preset_Down_png`, `Previous_Preset_Normal_png`, `Previous_Preset_Over_png`, `Redo_Disabled_png`, `Redo_Down_png`, `Redo_Normal_png`, `Redo_Over_png`, `Undo_Disabled_png`, `Undo_Down_png`, `Undo_Normal_png`, `Undo_Over_png`, `Volume_Background_png`, `Volume_Handle_png`
- Images/Parts_Dark_Mode: `B_Button_Down_Dark_png`, `B_Button_Normal_Dark_png`, `Bypass_Off_Dark_png`, `Bypass_On_Dark_png`, `Cog_Icon_Small_Down_png`, `Cog_Icon_Small_Normal_png`, `Drag_And_Drop_Thumbnail_png`, `Keyboard_Down_Dark_png`, `Keyboard_Normal_Dark_png`, `Line_Handle_Dark_Mode_png`, `Loop_Off_Dark_png`, `Loop_On_Dark_png`, `Play_Button_Down_png`, `Play_Button_Normal_png`, `Retrigger_Icon_Off_Dark_png`, `Retrigger_Icon_On_Dark_png`, `Sample_Title_Button_Down_Dark_png`, `Sample_Title_Button_Normal_Dark_png`, `Sequencers_Down_Dark_png`, `Sequencers_Down_LED_Off_Dark_png`, `Sequencers_LED_Dark_png`, `Sequencers_Normal_Dark_png`, `Synth_Title_Button_Down_Dark_png`, `Synth_Title_Button_Normal_Dark_png`, `Tab_Down_Dark_png`, `Tab_Normal_Dark_png`, `Tab_Over_Dark_png`
- Parts_Dark_Mode/Extra_Expression_Icons: `Bank_Expr_Icon_png`, `Effects_Expr_Icon_png`, `Pan_Expr_Icon_png`, `Probability_Expr_Icon_png`, `Release_Expr_Icon_png`, `Resonance_Expr_Icon_png`, `Roll_Expr_Icon_png`, `Sample_Expr_Icon_png`, `Skip_Expr_Icon_png`, `Snapshot_Expr_Icon_png`, `Speed_Expr_Icon_png`
- Resources/Cursors: `DrawingPencilCursor2x_png`, `DrawingPencilCursor_png`, `SliceFromEndCursor2x_png`, `SliceFromEndCursor_png`, `pencil2x_png`, `pencil_png`, `pencilblack2x_png`, `pencilblack_png`
- Resources/Icons: `AppIcon1024_png`, `SquareLogo1024px_png`
- Resources/Images: `Check_Line_png`, `Check_Mark_png`, `Decrement_Down_png`, `Decrement_Normal_png`, `Decrement_Over_png`, `Down_Arrow_Over_png`, `Down_Arrow_png`, `Drag_And_Drop_Icon_png`, `Increment_Down_png`, `Increment_Normal_png`, `Increment_Over_png`, `Invert_Button_Off_png`, `Invert_Button_On_png`, `Preset_Next_Normal_png`, `Resize_Corner_png`, `Title_Dice_Button_Down_png`, `Title_Dice_Button_Nomal_png`, `Title_Dice_Button_Over_png`

**SVG files** (`SvgPath` `svg-file`): `Icon_Detune_svg`, `Icon_FM_svg`, `Icon_Note_svg`, `Icon_Sub_svg`, `Tickbox_Down_svg`, `Tickbox_Normal_svg`

**Fonts** (`font`, `label-font`): `FontAudio_ttf`, `LSANSDI_TTF`, `LSANSDO_TTF`, `LSANSD_TTF`, `LSANSI_TTF`, `LSANSO_TTF`, `LSANS_TTF`, `LTYPEBO_TTF`, `LTYPEB_TTF`, `LTYPEO_TTF`, `LTYPE_TTF`, `NunitoBlackItalic_ttf`, `NunitoBlack_ttf`, `NunitoBoldItalic_ttf`, `NunitoBold_ttf`, `NunitoExtraBoldItalic_ttf`, `NunitoExtraBold_ttf`, `NunitoExtraLightItalic_ttf`, `NunitoExtraLight_ttf`, `NunitoItalic_ttf`, `NunitoLightItalic_ttf`, `NunitoLight_ttf`, `NunitoMediumItalic_ttf`, `NunitoMedium_ttf`, `NunitoRegular_ttf`, `NunitoSemiBoldItalic_ttf`, `NunitoSemiBold_ttf`

### Mega Tune

**Filmstrips** (knob and switch images; `filmstrip` plus `num-filmstrip-images`):

- `Blank_IconKnobV3_2_bi_png`: 128 frames (Filmstrips)
- `Blank_IconKnobV3_2_png`: 128 frames (Filmstrips)
- `knob_2_orange_dark_png`: 128 frames (Filmstrips)
- `knob_4_bipolar_orange_dark_png`: 128 frames (Filmstrips)
- `knob_4_polar_orange_dark_png`: 128 frames (Filmstrips)

**Other images** (`background-image`, `image`, ImageButton states), by folder:

- Filmstrips/Savage Filmstrips: `Savage_Knob_Large_V1_png`, `Savage_Knob_Small_Bi_V1_png`, `Savage_Knob_Small_V4_png`
- Images/Background_Panels: `Bottom_Edge_png`, `Bottom_Left_Corner_png`, `Bottom_Right_Corner_png`, `Knob_Panel_png`, `Lower_Left_Edge_No_Crease_png`, `Lower_Left_Edge_png`, `Lower_Panel_No_Crease_png`, `Lower_Panel_png`, `Lower_Right_Edge_No_Crease_png`, `Lower_Right_Edge_png`, `Middle_Left_Edge_No_Crease_png`, `Middle_Left_Edge_png`, `Middle_Panel_No_Crease_png`, `Middle_Panel_png`, `Middle_Right_Edge_No_Crease_png`, `Middle_Right_Edge_png`, `Sequence_Select_Edge_Left_png`, `Sequence_Select_Edge_Right_png`, `Sequence_Select_Middle_png`, `Sound_Select_Edge_Left_png`, `Sound_Select_Edge_Right_png`, `Sound_Select_Middle_png`, `Top_Bar_png`, `Top_Left_Corner_png`, `Top_Right_Corner_png`, `Upper_Left_Edge_png`, `Upper_Panel_png`, `Upper_Right_Edge_png`
- Images/Parts: `Bypass_Off_png`, `Bypass_On_png`, `EQ_Info_Background_png`, `Filter_Line_2_png`, `Filter_Line_png`, `Filter_Line_x3_png`, `Filter_Line_x4_png`, `Frequency_Scale_png`, `Gain_Scale_png`, `Hamburger_Icon_png`, `Input_Background_png`, `Input_Gain_Handle_png`, `Knob_Back_png`, `Knob_Indicator_png`, `Knob_Shadow_png`, `Listen_Icon_Down_png`, `Listen_Icon_Normal_png`, `Logo_Button_Down_png`, `Logo_Button_Normal_png`, `Logo_png`, `MIDI_Corner_Bottom_Left_png`, `MIDI_Corner_Bottom_Right_png`, `MIDI_Corner_Top_Left_png`, `MIDI_Corner_Top_Right_png`, `Midi_File_Icon_png`, `Next_Button_Down_png`, `Next_Button_Normal_png`, `Next_Button_Over_png`, `Next_Preset_Down_png`, `Next_Preset_Normal_png`, `Next_Preset_Over_png`, `Options_Close_png`, `Options_Down_png`, `Options_Normal_png`, `Panic_Down_png`, `Panic_Normal_png`, `Previous_Button_Down_png`, `Previous_Button_Normal_png`, `Previous_Button_Over_png`, `Previous_Preset_Down_png`, `Previous_Preset_Normal_png`, `Previous_Preset_Over_png`, `Redo_Disabled_png`, `Redo_Down_png`, `Redo_Normal_png`, `Redo_Over_png`, `Show_Editor_Button_Off_png`, `Show_Editor_Button_On_png`, `Tools_Arrow_png`, `Tools_Pencil_png`, `Tools_Slice_png`, `Undo_Disabled_png`, `Undo_Down_png`, `Undo_Normal_png`, `Undo_Over_png`, `Volume_Background_png`, `Volume_Handle_png`
- Images/Parts_Dark_Mode: `Bypass_Corner_Down_Dark_png`, `Bypass_Corner_Normal_Dark_png`, `Options_Down_Dark_png`, `Options_Normal_Dark_png`
- Images/Reverb_Units: `Boutique_Pedal_png`, `Budget_Reverb_png`, `Comp_1176_png`, `Desk_png`, `Digital_Delay_Rack_png`, `Distressor_png`, `Large_Chip_png`, `Small_Chip_png`, `Small_Pedal_png`, `Studio_Reverb_png`, `Tape_Echo_png`, `Transformer_png`, `Vintage_Reverb_png`
- Resources/Cursor: `DrawingPencilCursor2x_png`, `DrawingPencilCursor_png`, `SliceFromEndCursor2x_png`, `SliceFromEndCursor_png`, `pencil2x_png`, `pencil_png`, `pencilblack2x_png`, `pencilblack_png`
- Resources/Filmstrips: `Teardrop_Knob_V3_png`
- Resources/Icons: `AppIcon1024_png`, `SquareLogo1024px_png`
- Resources/Images: `Alpha_64_64_png`, `BypassOff_png`, `BypassOn_png`, `Check_Line_png`, `Check_Mark_png`, `Cog1_png`, `Cross1_png`, `Decrement_Down_png`, `Decrement_Normal_png`, `Decrement_Over_png`, `Down_Arrow_Over_png`, `Down_Arrow_png`, `Drag_And_Drop_Icon_png`, `Glide_Icon_png`, `Hamburger_Icon_png`, `Increment_Down_png`, `Increment_Normal_png`, `Increment_Over_png`, `Invert_Button_Off_png`, `Invert_Button_On_png`, `Keyboard_Icon_Down_png`, `Keyboard_Icon_Normal_png`, `Kick_Icons_png`, `Kick_Line_png`, `Layer_Line_png`, `Link_Line_png`, `Loop_Off_png`, `Loop_On_png`, `Lower_Buzz_icon_png`, `Lower_Detune2_Icon_png`, `Lower_Detune_Icon_png`, `Lower_FM_icon_png`, `Lower_Filter_icon_png`, `Lower_Harmony_Icon_png`, `Lower_Note_icon_png`, `Master_Volume_Background2_png`, `Note_Icon_png`, `Options_Button_Down_png`, `Options_Button_Normal_png`, `Preset_Next_Down_png`, `Preset_Next_Normal_png`, `Preset_Next_Over_png`, `Preset_Previous_Down_png`, `Preset_Previous_Normal_png`, `Preset_Previous_Over_png`, `Redo_Disabled_png`, `Redo_Down_iOS_png`, `Redo_Down_png`, `Redo_Normal_png`, `Redo_Over_png`, `Resize_Corner_png`, `Retrigger_Icon_Off_png`, `Retrigger_Icon_On_png`, `ShowControlsOff_png`, `ShowControlsOn_png`, `Tab_Down_png`, `Tab_Normal_png`, `Tab_Over_png`, `Title_Button_Down_png`, `Title_Button_Nomal_png`, `Title_Button_Over_png`, `Title_Dice_Button_Down_png`, `Title_Dice_Button_Nomal_png`, `Title_Dice_Button_Over_png`, `Title_Text_Button_Down_png`, `Title_Text_Button_Nomal_png`, `Title_Text_Button_Over_png`, `Top_Bar_BG_png`, `Undo_Disabled_png`, `Undo_Down_iOS_png`, `Undo_Down_png`, `Undo_Normal_png`, `Undo_Over_png`, `Width_Icon_png`, `preset_menu_background_normal_png`, `preset_menu_background_png`, `preset_menu_background_shown_png`

**SVG files** (`SvgPath` `svg-file`): `Gain_Scale_Vector_svg`, `Icon_Tune_Depth_svg`, `Icon_Tune_Detune_svg`, `Icon_Tune_Flex_svg`, `Icon_Tune_Humanize_svg`, `Icon_Tune_Speed_svg`, `Key_Black_Bypassed_svg`, `Key_Black_Off_svg`, `Key_Black_On_svg`, `Key_White_Bypassed_svg`, `Key_White_Off_svg`, `Key_White_On_svg`, `Knob_Dots_svg`, `Panel_Hatch_End_Left_svg`, `Panel_Hatch_End_Right_svg`, `Pencil_Down_svg`, `Pencil_Over_svg`, `Tickbox_Down_svg`, `Tickbox_Normal_svg`, `Tickbox_Over_svg`, `Title_Tune_svg`

**Fonts** (`font`, `label-font`): `FontAudio_ttf`, `LSANSDI_TTF`, `LSANSDO_TTF`, `LSANSD_TTF`, `LSANSI_TTF`, `LSANSO_TTF`, `LSANS_TTF`, `LTYPEBO_TTF`, `LTYPEB_TTF`, `LTYPEO_TTF`, `LTYPE_TTF`, `LcdDots_ttf`, `NunitoBlackItalic_ttf`, `NunitoBlack_ttf`, `NunitoBoldItalic_ttf`, `NunitoBold_ttf`, `NunitoExtraBoldItalic_ttf`, `NunitoExtraBold_ttf`, `NunitoExtraLightItalic_ttf`, `NunitoExtraLight_ttf`, `NunitoItalic_ttf`, `NunitoLightItalic_ttf`, `NunitoLight_ttf`, `NunitoMediumItalic_ttf`, `NunitoMedium_ttf`, `NunitoRegular_ttf`, `NunitoSemiBoldItalic_ttf`, `NunitoSemiBold_ttf`, `OpenSansBoldItalic_ttf`, `OpenSansBold_ttf`, `OpenSansItalic_ttf`, `OpenSansRegular_ttf`, `OpenSansSemiBoldItalic_ttf`, `OpenSansSemiBold_ttf`


## 9a. Your own images, filmstrips and text files

A preset can carry its own files. The plugin keeps them with the preset (and in the host's saved session) and GUI items use them by name, exactly like a built-in resource. A file with the same name as a built-in one replaces it while the preset is loaded.

They live in a `userResources` block inside `<Parameters>`, after `</guiNodes>`:

```xml
  <userResources>
    <Image name="walnut_knob.png" base64:data="367412.IBkSG0fBZn..."/>
  </userResources>
```

- Every file is an `Image` entry, whatever its type. `name` is the file name (letters, digits, `_`, `-`, `.`); items can refer to it as `walnut_knob.png` or `walnut_knob_png`.
- `base64:data` is the file's bytes in JUCE's own text encoding, which is **not** standard base64. Use `tools/embed_resource.py`: `python3 tools/embed_resource.py "My Synth.preset" walnut_knob.png` adds or replaces the entry. If you only have this guide, the encoding is: the byte count in decimal, a `.`, then one character per 6 bits, taking the file as one little-endian number (the lowest 6 bits first), from the alphabet `.ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+`, with `ceil(bytes * 8 / 6)` characters in all. In Python:

```python
TABLE = ".ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+"
def juce_base64(data: bytes) -> str:
    n = int.from_bytes(data, "little")
    chars = (len(data) * 8 + 5) // 6
    return f"{len(data)}." + "".join(TABLE[(n >> (6 * i)) & 63] for i in range(chars))
```

  Without a way to run code you can't produce this encoding: stick to the built-in resources.
- **Where embedded files work:** `filmstrip` and `image` on `Slider`; `filmstrip` and the button images on `PropertyControl`; `image` on `Image`; `normal-image`, `down-image` and `over-image` on `ImageButton` and the radio buttons; the menu images on `PresetMenu` and `SubPresetMenu`; `svg-file` on `SvgPath`; `label-file` and `value-file` (text files, one entry per line) on `ParameterLabel` and `label-file` on `PopupMenu`; the meter filmstrip. A View's `background-image` only takes built-in images: put an `Image` item behind the View's contents.
- **A missing name fails quietly:** a Slider with an unknown filmstrip falls back to a plain drawn knob. `tools/check_gui.py` reports names that are neither built in nor embedded.
- **Filmstrips:** all frames in one PNG, stacked top to bottom (or side by side), the first frame at the minimum value; `num-filmstrip-images` is the frame count. Render at twice the size the knob is shown at the design size (a knob shown 80 px wide wants 160 px frames) so it stays sharp on high-resolution screens. A rotary sweep of 300 degrees, from 7 o'clock to 5 o'clock, matches the built-in knobs.
- **Keep files small:** every preset carries its own copy. Reduce PNGs to 256 colours where it doesn't show (a 128-frame 160 px knob is about 350 KB that way, against 4 MB straight from the renderer), and reuse one filmstrip for every knob of a kind (one size for the main knob and one for the rest is plenty).
- **Clean alpha:** render knobs without a baked shadow (`NO_SHADOW=1` for `tools/blender_knob.py`) and let the GUI draw the shadow. A baked shadow suits only the panel colour it was made for, leaves a faint square over the frame on light panels, and breaks into blotches when reduced to 256 colours. `tools/finish_strip.py <frames folder> <out.png>` stacks the frames, clears stray faint alpha and reduces the colours in one step.
- **Ready-made knobs:** `examples/knobs/` holds finished 128-frame knob filmstrips (its README lists each one's look, frame size and the backgrounds it suits). Download the PNG (`https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/examples/knobs/<file>.png`), embed it with `tools/embed_resource.py` and set `filmstrip="<file>.png" num-filmstrip-images="128"`. A filmstrip shows at any size; it is sharpest shown at half its frame size or smaller. The library knobs have no baked shadow, so they suit any panel colour: give the `Slider` its own shadow (`shadow-enable="1"`, `shadow-colour`, `glow-radius`, with `padding` so the shadow has room, section 4 rule 8).
- **Making them:** if you can run code, draw images with an image library (Pillow, cairo), or render 3D knobs with Blender's Python module: `tools/blender_knob.py` renders a knob filmstrip with fixed lighting and a transparent background (`pip install bpy`, Python 3.13; about 4 minutes for 128 frames on a laptop CPU), and its materials and shapes are easy to change; finish the frames with `tools/finish_strip.py`. Original designs only: no copies of another product's knobs, logos or panel art.

## 10. Checklist

1. The file parses; UTF-8 without a byte order mark, CRLF, plain ASCII.
2. `Parameters` root with `presetPath=""`; the `Settings` line exactly as in section 2.
3. The Root guiNode comes first and holds one `View id="Root"` with the kept parts from section 3 and your `Body`.
4. Thump One / Buzz Zone: the patch is in the `Utility Strip` guiNode after the Root. Mega Tune: the Mode's PARAM lines and three guiNodes are in, and `Effect Controls` / `Tweak Controls` exist in your Body.
5. Every `parameter` is a real id (`toybox-parameters.md`) or a macro; each patch macro is used once in the patch.
6. Every image, filmstrip, SVG and font name is in section 9 for that plugin or embedded in the preset (section 9a); a filmstrip you made has frames at least twice the size the knob is shown at.
7. Every control has a tooltip; no other company's names or logos.
8. Sizes in `%` where they should scale; nothing depends on a window size below the plugin's minimum.
9. `tools/check_gui.py` (and, for the patch, `tools/check_mode.py`) reports no errors.

<!-- END OF TOYBOX-GUI -->
