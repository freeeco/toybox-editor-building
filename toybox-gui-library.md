# Toybox GUI Library

Every GUI item type, property and colour available to a Toybox plugin GUI: the items of the GUI framework plus the Toybox items. Use it with `toybox-gui.md` (custom GUIs) and `toybox-panels.md` (Utility Strip panels). Generated from the item sources: property names, types, defaults and the descriptions shown in the plugins' GUI editor.

**92 item types** (including View), **1216 type-specific properties**, plus the common
properties every item shares.

## Conventions

- **Colours:** ARGB hex (`FF5D53B9`; first byte is alpha) or a palette colour name from the
  stylesheet's `Palettes`.
- **Gradients:** `linear-gradient(<angle>,<stop>% <colour>,<stop>% <colour>,...)` or
  `radial-gradient(...)` with the same form. Angle in degrees; stops in percent (stops without a
  percentage are spaced evenly). Colours can be hex or palette names. Example:
  `linear-gradient(0,0% FF574EA4,64% FF5D53B9,100% FF5D53B9)`.
- **Sizes:** most size properties take pixels or a percentage (usually of the item's height;
  some items have a `stretch-horizontal` switch to use the width instead).
- **Bindings:** properties ending in `-value` (and Choice properties offering GUI properties) bind
  to a GUI property path such as `panel:enable` or `gui:show_trigger_panel`; `parameter`
  properties bind to a plugin parameter id. A bound value drives the item live.
- **Styles:** the `<Styles>` block holds `Nodes`, `Classes` (applied with `class="a b"`, can be
  switched by an `active` property and media sizes), `Types` (defaults per item type) and
  `Palettes` (named colours).
- **Look and feels** (`lookAndFeel`): `Basics` (default; base class), `Toybox`, `FoleysFinest`,
  `Skeuomorphic`, `LookAndFeel_V1`-`V4`, `CustomLookAndFeel`, `PopupMenuLookAndFeel`,
  `FileMenuLookAndFeel`, `SettingsMenuLookAndFeel`, `RootLookAndFeel`.

## Common properties (every item)

Every item has the Node, Decorator and Item properties below; Views add the Container ones.
The Item section is where the shared **opacity, glow and drop shadow** live: `glow-radius` > 0
renders a blurred copy of the item behind it (offset by `glow-distance` at `glow-angle`), and
`shadow-enable` tints that copy with `shadow-colour` to make it a drop shadow.

### Node

| Property | Description |
|---|---|
| `id` | Name for the item. Used to find it from code and to style it by id in the stylesheet |
| `class` | Style classes applied to the item, from the stylesheet. Several can be selected |

### Decorator

| Property | Description |
|---|---|
| `visibility` | Property that shows or hides the item. Non-zero shows it. Overrides Visible while set |
| `visible` | Shows or hides the item. Ignored while Visibility is bound to a property |
| `caption` | Text drawn on the item. Takes a strip of Caption Size pixels from the content area |
| `caption-size` | Height of the strip reserved for the caption, in pixels. The text is drawn at 80% of this |
| `caption-color` | Colour of the caption text |
| `caption-placement` | Where the caption sits. Top and bottom take a strip off the content area, left and right take a column, centred draws over the whole item |
| `tooltip` | Text shown when the mouse hovers over the item. Type \ /  for a new line |
| `title` | Name read out by screen readers |
| `accessibility` | Makes the item visible to screen readers |
| `description` | Longer description read out by screen readers |
| `help-text` | Extra help read out by screen readers |
| `focus-order` | Position of the item when tabbing with the keyboard. Lower numbers come first, 0 is automatic |
| `margin` | Gap between the item's edge and its background card, in pixels or a percentage of the item's height. One value for all sides, two for vertical and horizontal, or four for top, right, bottom and left, e.g. 10 5% 10 5% |
| `padding` | Gap between the background card and the contents, in pixels or a percentage of the item's height. Takes the same forms as Margin |
| `border` | Width of the line drawn around the background card, in pixels. 0 draws no line |
| `radius` | Rounds the corners of the background card and border, in pixels |
| `border-color` | Colour of the border line |
| `background-color` | Fill colour of the background card. Transparent by default |
| `tab-caption` | Text on the item's tab when its parent is a tabbed view. Uses Caption when empty |
| `tab-color` | Colour of the item's tab when its parent is a tabbed view |
| `lookAndFeel` | The look and feel that draws the item and its children |
| `background-image` | Image from the plugin's resources drawn on the background card. SVG files are drawn as vector graphics |
| `image-placement` | How the background image fits the card: centred keeps its own size, fill scales it to cover the card and crops the overflow, stretch scales it to fit exactly and may distort it |
| `background-alpha` | Opacity of the background image, 0 to 1 |
| `background-gradient` | Gradient fill for the background card, drawn instead of the background colour |

### Item (position, transform, glow and shadow)

| Property | Description |
|---|---|
| `pos-x` | Left edge of the item inside its parent, in pixels or a percentage of the parent's width, e.g. 50%. Only used when the parent's Display is contents |
| `pos-y` | Top edge of the item inside its parent, in pixels or a percentage of the parent's height. Only used when the parent's Display is contents |
| `pos-width` | Width of the item, in pixels or a percentage of the parent's width. 100% when empty. Only used when the parent's Display is contents |
| `pos-height` | Height of the item, in pixels or a percentage of the parent's height. 100% when empty. Only used when the parent's Display is contents |
| `dont-snap-to-pixels` | Keeps fractional positions and sizes instead of rounding to whole pixels, for smooth movement when animating. Adds a transform, so costs a little CPU |
| `width` | Width of the item in a flexbox, in pixels. In a row layout it is only the starting size, Flex Grow and Flex Shrink still adjust it, set both to 0 to keep it fixed. In a column layout it is used as is |
| `height` | Height of the item in a flexbox, in pixels. In a column layout it is only the starting size, Flex Grow and Flex Shrink still adjust it, set both to 0 to keep it fixed. In a row layout it is used as is |
| `min-width` | Smallest width the item can shrink to, in pixels. Works in both contents and flexbox layouts |
| `min-height` | Smallest height the item can shrink to, in pixels. Works in both contents and flexbox layouts |
| `max-width` | Largest width the item can grow to, in pixels. Works in both contents and flexbox layouts |
| `max-height` | Largest height the item can grow to, in pixels. Works in both contents and flexbox layouts |
| `flex-grow` | How much of the spare space in a flexbox the item takes, relative to its siblings. 0 takes none, 1 is the default |
| `flex-shrink` | How much the item gives up when a flexbox runs out of space, relative to its siblings. 0 never shrinks, 1 is the default |
| `flex-order` | Position of the item in a flexbox. Lower numbers come first, whatever the order in the tree |
| `flex-row` | Row the item sits in when the parent has Flex Rows above 1, starting at 0. Rows beyond the last are clamped to it |
| `flex-align-self` | Overrides the parent's Align Items for this item only: stretch fills across the flow, start, end and center place it at an edge or the middle, auto uses the parent's setting. Stretch when empty |
| `scale` | Scales the item around its origin. 1 is normal size, 0.5 half, 2 double. Multiplied by Scale Value |
| `width-scale` | Scales the item sideways only, around its origin. 1 is normal width. Multiplied by Width Scale Value |
| `height-scale` | Scales the item vertically only, around its origin. 1 is normal height. Multiplied by Height Scale Value |
| `horizontal-position` | Shifts the item sideways by a fraction of its own width, e.g. 0.5 moves it half its width to the right. Negative moves it left. Added to Horizontal Value |
| `vertical-position` | Shifts the item up or down by a fraction of its own height, e.g. 0.5 moves it half its height down. Negative moves it up. Added to Vertical Value |
| `rotate` | Rotates the item around its origin, in turns. 0.25 is a quarter turn clockwise, 1 is a full turn. Added to Rotate Value |
| `opacity` | Fades the item, 0 is invisible and 1 is solid. Added to Opacity Value |
| `glow-radius` | Blur size of the glow drawn behind the item, in pixels or a percentage of the item's height. 0 turns the glow off |
| `glow-distance` | How far the glow is pushed away from the item, in pixels or a percentage of the item's height. 0 keeps it centred |
| `glow-angle` | Direction the glow is pushed in, in turns clockwise. 0 is up, 0.25 right, 0.5 down, 0.75 left |
| `glow-opacity` | Opacity of the glow, 0 to 1 |
| `shadow-enable` | Draws the glow as a solid shape in Shadow Colour instead of a blurred copy of the item's own colours |
| `shadow-colour` | Colour of the glow when Shadow Enable is on |
| `redraw-all` | Repaints the item after every glow render so the glow follows changing contents. Costs CPU, leave off for static items |
| `origin-x` | The point the item scales and rotates around, sideways: left edge, centre or right edge. Centre when empty |
| `origin-y` | The point the item scales and rotates around, vertically: top edge, centre or bottom edge. Centre when empty |
| `origin-x-offset` | Moves the origin sideways, in pixels or a percentage of the item's width. Measured from the left edge when Origin X is empty |
| `origin-y-offset` | Moves the origin up or down, in pixels or a percentage of the item's height. Measured from the top edge when Origin Y is empty |
| `scale-value` | Property multiplied into Scale, for animating the size from the plugin |
| `width-scale-value` | Property multiplied into Width Scale |
| `height-scale-value` | Property multiplied into Height Scale |
| `horizontal-position-value` | Property added to Horizontal, for animating the position from the plugin |
| `vertical-position-value` | Property added to Vertical |
| `rotate-value` | Property added to Rotate, for animating the rotation from the plugin |
| `opacity-value` | Property added to Opacity, for fading the item from the plugin |

### Container (View only)

| Property | Description |
|---|---|
| `display` | How the children are laid out: contents places each by its own X, Y, Width and Height, flexbox flows them in rows or columns, tabbed shows one at a time |
| `view-aspect` | Locks the content area to a width to height ratio, e.g. 2 for twice as wide as high, with empty space around it inside the view. Empty or 0 is off |
| `view-justification` | Where the aspect locked content sits when the view is wider than it: left, centre or right |
| `repaint-hz` | How many times a second the plots and meters in this view are checked for a redraw. 30 by default |
| `scroll-mode` | Adds scroll bars when the contents are bigger than the view: none, horizontal, vertical or both |
| `tab-height` | Height of the tab bar in a tabbed view, in pixels. 0 hides the bar so the tab is chosen by Selected Tab or Parameter instead |
| `tab-selected` | Property holding the index of the visible tab, starting at 0. Changing it switches tabs |
| `parameter` | (no description in the code) |
| `flex-direction` | Direction the children flow: row left to right, row-reverse right to left, column top to bottom, column-reverse bottom to top |
| `flex-wrap` | What happens when the children do not fit: nowrap squeezes them onto one line, wrap starts a new row or column, wrap-reverse stacks the new lines the other way |
| `flex-align-content` | How wrapped lines share the space across the flow: stretch fills it, start, end and center pack them, space-around and space-between spread them out |
| `flex-align-items` | Where the children sit across the flow direction: stretch fills the space (unless a child has its own Width or Height), start, end or center |
| `flex-justify-content` | Where the children sit along the flow direction: start, end, center, space-around or space-between |
| `flex-rows` | Splits a row flexbox into this many fixed height rows, each flowing left to right on its own. 1 is the default, a single row |
| `flex-row-height` | Height of each row when Flex Rows is above 1, in pixels. The rows stack top to bottom and the view scrolls when they do not fit |
| `pass-mouse-clicks` | Lets clicks on empty parts of the view fall through to whatever is behind it. The children still get their clicks |
| `buffer-to-image` | Keeps a cached image of the children so they are not repainted every frame. Faster for static contents, slower for animated ones |
| `focus-container` | Groups the children for focus navigation: none is the default, container groups them for screen readers, key-container groups them for Tab key and keyboard focus |

## Building blocks for procedural panels

The items most useful for drawing panels, ornaments and controls without PNGs. Their effect
properties (on top of the common glow and shadow):

| Item | Effect properties | Colours |
|---|---|---|
| Rectangle | `corner-radius`, `line-width`, `dash-length`, `dash-offset`, `line-gradient`, `fill-gradient`, `outer-glow-radius`, `outer-glow-spread`, `outer-glow-opacity`, `inner-glow-radius`, `inner-glow-spread`, `inner-glow-opacity` | `line`, `fill`, `outer-glow`, `inner-glow` |
| Circle | `line-width`, `dash-length`, `dash-offset`, `line-gradient`, `fill-gradient`, `outer-glow-radius`, `outer-glow-spread`, `outer-glow-opacity`, `inner-glow-radius`, `inner-glow-spread`, `inner-glow-opacity` | `line`, `fill`, `outer-glow`, `inner-glow` |
| Line | `line-width`, `line-gradient`, `dash-length` | `line` |
| Shape | `star-inner-radius`, `corner-radius`, `line-width`, `dash-length`, `line-gradient`, `fill-gradient`, `outer-glow-radius`, `outer-glow-spread`, `outer-glow-opacity`, `inner-glow-radius`, `inner-glow-spread`, `inner-glow-opacity` | `line`, `fill`, `outer-glow`, `inner-glow` |
| SvgPath | `corner-radius`, `line-width`, `dash-length`, `dash-offset`, `line-gradient`, `fill-gradient`, `outer-glow-radius`, `outer-glow-spread`, `outer-glow-opacity`, `inner-glow-radius`, `inner-glow-spread`, `inner-glow-opacity` | `line`, `fill`, `outer-glow`, `inner-glow` |
| RotaryArc | `line-width`, `line-gradient`, `fill-gradient`, `thumb-gradient` | `line`, `fill`, `thumb` |
| DropShadow | `radius`, `corner-radius`, `spread`, `opacity` | `colour` |
| Image | (none beyond common) |  |
| ImageButton | (none beyond common) |  |
| ImageRadioButton | (none beyond common) |  |
| GlowingRadioButton | `glow-min`, `glow-max` |  |
| ImageMeter | (none beyond common) |  |
| ArtisticText | `text-gradient`, `text-outline-width`, `text-outline-gradient`, `text-shadow-x`, `text-shadow-y` | `label-text`, `text-outline-color`, `text-shadow-color` |
| Text | (none beyond common) | `label-background`, `label-outline`, `label-text`, `label-editing-background`, `label-editing-outline`, `label-editing-text` |
| PaletteColour | (none beyond common) |  |
| Slider | (none beyond common) | `slider-background`, `slider-thumb`, `slider-track`, `rotary-fill`, `rotary-outline`, `slider-text`, `slider-text-background`, `slider-text-highlight`, `slider-text-outline` |

## Item types

- **Drawing & Layout:** [Rectangle](#rectangle), [Circle](#circle), [Line](#line), [Shape](#shape), [RotaryArc](#rotaryarc), [Image](#image), [DropShadow](#dropshadow), [SvgPath](#svgpath), [PaletteColour](#palettecolour), [ArtisticText](#artistictext), [Text](#text)
- **Controls:** [Slider](#slider), [ComboBox](#combobox), [TextButton](#textbutton), [ToggleButton](#togglebutton), [Label](#label), [XYDragComponent](#xydragcomponent), [KeyboardComponent](#keyboardcomponent), [DrumpadComponent](#drumpadcomponent), [ListBox](#listbox), [PresetMenu](#presetmenu), [SubPresetMenu](#subpresetmenu), [ImageButton](#imagebutton), [ImageRadioButton](#imageradiobutton), [GlowingRadioButton](#glowingradiobutton), [PopupMenu](#popupmenu), [EnvelopeEditor](#envelopeeditor), [ADSREditor](#adsreditor), [ParameterLabel](#parameterlabel), [MouseArea](#mousearea), [PropertyChooser](#propertychooser), [ParamPropDragAndDrop](#parampropdraganddrop), [PropertyControl](#propertycontrol)
- **Meters & Plots:** [Plot](#plot), [Meter](#meter), [ImageMeter](#imagemeter), [EQPlot](#eqplot), [EQSumPlot](#eqsumplot)
- **Animation:** [AnimateV1](#animatev1), [Animate](#animate)
- **Utility:** [WebBrowserComponent](#webbrowsercomponent), [Evaluate](#evaluate), [Trigger](#trigger), [Clock](#clock), [Delay](#delay), [Hold](#hold), [Switch](#switch), [Smoother](#smoother), [Bang](#bang), [GuiLFO](#guilfo), [GuiProperty](#guiproperty), [LoadXML](#loadxml), [SetParameter](#setparameter), [Setting](#setting), [WindowResizer](#windowresizer), [Tooltips](#tooltips), [Keys](#keys), [SystemInfoLabel](#systeminfolabel), [DragToReorder](#dragtoreorder), [InputPort](#inputport), [OutputPort](#outputport), [NodeEditor](#nodeeditor)
- **MIDI:** [MidiLearn](#midilearn), [MidiEditor](#midieditor), [MidiFileDropper](#midifiledropper), [SequencePresetMenu](#sequencepresetmenu), [SequenceDragToExport](#sequencedragtoexport), [SequenceRenderPanel](#sequencerenderpanel), [Transport](#transport), [NewMidiLearn](#newmidilearn), [Playhead](#playhead), [Clip](#clip), [Playlist](#playlist), [Modifier](#modifier), [MidiTrigger](#miditrigger), [LFO](#lfo), [Envelope](#envelope), [Generator](#generator), [Calculator](#calculator), [Mapper](#mapper), [Arpeggiator](#arpeggiator), [Mseg](#mseg)
- **DSP:** [AudioCollection](#audiocollection), [SendValueToRNBO](#sendvaluetornbo), [SaveRNBOBuffer](#savernbobuffer), [LoadRNBOSnapshot](#loadrnbosnapshot), [SendMidiToRNBO](#sendmiditornbo)
- **Samples:** [SamplePanel](#samplepanel), [SampleDropper](#sampledropper)
- **Other:** [Comment](#comment), [Arrow](#arrow)

## Drawing & Layout

### Rectangle

Filled or outlined rectangle (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `corner-radius` | Number |  |  | Corner radius in pixels or percentage |
| `stretch-horizontal` | Toggle |  |  | Use width instead of height as the reference for percentage values |
| `square` | Toggle |  |  | Constrain to a perfect square |
| `horizontal-justification` | Choice | pHorizontalOptions[1] | left, center, right | Horizontal position when square mode is enabled |
| `vertical-justification` | Choice | pVerticalOptions[1] | top, center, bottom | Vertical position when square mode is enabled |
| `line-width` | Number |  |  | Width of the outline stroke in pixels or percentage |
| `end-cap` | Choice | pEndCapOptions [0] | butt, square, rounded | End cap style for the stroke |
| `joint-style` | Choice | pJointStyleOptions [0] | mitered, curved, beveled | Joint style where stroke segments meet at corners |
| `dash-length` | Number |  |  | Length of each dash in pixels or percentage (0 = solid line) |
| `gap-length` | Number |  |  | Length of gap between dashes in pixels or percentage (0 = same as dash length) |
| `dash-offset` | Number |  |  | Offset to shift the dash pattern in pixels or percentage (useful for animation) |
| `line-gradient` | Gradient |  |  | Gradient applied to the outline stroke |
| `fill-gradient` | Gradient |  |  | Gradient applied to the rectangle fill |
| `outer-glow-radius` | Number |  |  | Blur radius for the outer glow effect |
| `outer-glow-spread` | Number |  |  | Spread distance for the outer glow effect |
| `outer-glow-opacity` | Number |  |  | Opacity of the outer glow (0 to 1) |
| `inner-glow-radius` | Number |  |  | Blur radius for the inner glow effect |
| `inner-glow-spread` | Number |  |  | Spread distance for the inner glow effect |
| `inner-glow-opacity` | Number |  |  | Opacity of the inner glow (0 to 1) |

Colours: `line`, `fill`, `outer-glow`, `inner-glow`

### Circle

Filled or outlined circle or ellipse (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `stretch` | Toggle |  |  | When enabled the circle stretches to fill the component bounds (ellipse). When disabled it remains a perfect circle. |
| `horizontal-justification` | Choice | pHorizontalOptions[1] | left, center, right | Horizontal position of the circle when stretch is off |
| `vertical-justification` | Choice | pVerticalOptions[1] | top, center, bottom | Vertical position of the circle when stretch is off |
| `line-width` | Number |  |  | Width of the outline stroke in pixels or percentage |
| `end-cap` | Choice | pEndCapOptions[0] | butt, square, rounded | End cap style for the stroke |
| `dash-length` | Number |  |  | Length of each dash in pixels or percentage (0 = solid line) |
| `gap-length` | Number |  |  | Length of gap between dashes in pixels or percentage (0 = same as dash length) |
| `dash-offset` | Number |  |  | Offset to shift the dash pattern in pixels or percentage (useful for animation) |
| `line-gradient` | Gradient |  |  | Gradient applied to the outline stroke |
| `fill-gradient` | Gradient |  |  | Gradient applied to the circle fill |
| `outer-glow-radius` | Number |  |  | Blur radius for the outer glow effect |
| `outer-glow-spread` | Number |  |  | Spread distance for the outer glow effect |
| `outer-glow-opacity` | Number |  |  | Opacity of the outer glow (0 to 1) |
| `inner-glow-radius` | Number |  |  | Blur radius for the inner glow effect |
| `inner-glow-spread` | Number |  |  | Spread distance for the inner glow effect |
| `inner-glow-opacity` | Number |  |  | Opacity of the inner glow (0 to 1) |

Colours: `line`, `fill`, `outer-glow`, `inner-glow`

### Line

Straight line between two points (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `direction` | Choice | pDirectionOptions [0] | horizontal, vertical, angled-up, angled-down | Direction of the line |
| `line-width` | Number |  |  | Width of the line in pixels or percentage |
| `line-gradient` | Gradient |  |  | Gradient applied to the line |
| `round-ends` | Toggle |  |  | Use rounded end caps on the line |
| `dash-length` | Number |  |  | Length of each dash in pixels or percentage (0 = solid line) |
| `gap-length` | Number |  |  | Length of gap between dashes in pixels or percentage (0 = same as dash length) |

Colours: `line`

### Shape

Custom polygon or path shape (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `shape` | Choice | pShapeOptions[0] | triangle, pentagon, hexagon, heptagon, octagon, 5 pointed star, 6 pointed star, 7 pointed star, 8 pointed star | Preset shape to draw |
| `star-inner-radius` | Number |  |  | Inner radius of star points as a ratio of the outer radius (0 to 1, star shapes only) |
| `rotation` | Number |  |  | Rotation of the shape in degrees, applied before fitting to bounds |
| `corner-radius` | Number |  |  | Corner rounding radius in pixels or percentage |
| `stretch-to-fit` | Toggle |  |  | Stretch the shape to fill the bounds (off = keep regular proportions) |
| `stretch-horizontal` | Toggle |  |  | Use width instead of height as the reference for percentage values |
| `square` | Toggle |  |  | Constrain to a perfect square |
| `horizontal-justification` | Choice | pHorizontalOptions[1] | left, center, right | Horizontal position of the shape within its bounds |
| `vertical-justification` | Choice | pVerticalOptions[1] | top, center, bottom | Vertical position of the shape within its bounds |
| `line-width` | Number |  |  | Width of the outline stroke in pixels or percentage |
| `end-cap` | Choice | pEndCapOptions [0] | butt, square, rounded | End cap style for the stroke |
| `joint-style` | Choice | pJointStyleOptions [0] | mitered, curved, beveled | Joint style where stroke segments meet at corners |
| `dash-length` | Number |  |  | Length of each dash in pixels or percentage (0 = solid line) |
| `gap-length` | Number |  |  | Length of gap between dashes in pixels or percentage (0 = same as dash length) |
| `line-gradient` | Gradient |  |  | Gradient applied to the outline stroke |
| `fill-gradient` | Gradient |  |  | Gradient applied to the shape fill |
| `outer-glow-radius` | Number |  |  | Blur radius for the outer glow effect |
| `outer-glow-spread` | Number |  |  | Spread distance for the outer glow effect |
| `outer-glow-opacity` | Number |  |  | Opacity of the outer glow (0 to 1) |
| `inner-glow-radius` | Number |  |  | Blur radius for the inner glow effect |
| `inner-glow-spread` | Number |  |  | Spread distance for the inner glow effect |
| `inner-glow-opacity` | Number |  |  | Opacity of the inner glow (0 to 1) |

Colours: `line`, `fill`, `outer-glow`, `inner-glow`

### RotaryArc

Arc segment that follows a value, for knob rings (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `arc-start` | Number |  |  | Starting position of the arc (0 to 1) |
| `arc-position` | Number |  |  | Current position of the arc (0 to 1) |
| `start-angle` | Number |  |  | Start angle of the arc in radians |
| `end-angle` | Number |  |  | End angle of the arc in radians |
| `arc-start-value` | Choice |  | GUI properties | Value that drives the arc start position |
| `arc-position-value` | Choice |  | GUI properties | Value that drives the arc position |
| `start-angle-value` | Choice |  | GUI properties | Value that drives the start angle |
| `end-angle-value` | Choice |  | GUI properties | Value that drives the end angle |
| `round-ends` | Toggle |  |  | Use rounded end caps on the arc |
| `line-width` | Number |  |  | Width of the arc stroke in pixels or percentage |
| `line-gradient` | Gradient |  |  | Gradient applied to the background arc track |
| `fill-gradient` | Gradient |  |  | Gradient applied to the value arc indicator |
| `thumb-gradient` | Gradient |  |  | Gradient applied to the arc thumb indicator |

Colours: `line`, `fill`, `thumb`

### Image

Displays a static image (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `image` | Choice | 0 |  | Select the image file to display |
| `stretch-mode` | Choice | pStretchModeOptions [0] | original-size, maintain-aspect, stretch-to-fit, fill, only-reduce, only-increase | How the image is scaled to fit its bounds |
| `horizontal-justification` | Choice | pHorizontalJustificationOptions [0] | left, center, right | Horizontal alignment of the image within its bounds |
| `vertical-justification` | Choice | pVerticalJustificationOptions [0] | top, center, bottom | Vertical alignment of the image within its bounds |

### DropShadow

Creates a drop shadow effect (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `radius` | Number |  |  | Blur radius of the drop shadow |
| `corner-radius` | Number |  |  | Corner radius of the shadow shape |
| `stretch-horizontal` | Toggle |  |  | Use width instead of height as the reference for percentage values |
| `spread` | Number |  |  | Spread distance for the shadow |
| `opacity` | Number |  |  | Opacity of the shadow (0 to 1) |
| `offset-x` | Number |  |  | Horizontal offset of the shadow in pixels or percentage |
| `offset-y` | Number |  |  | Vertical offset of the shadow in pixels or percentage |
| `size` | Number |  |  | Size multiplier for the shadow shape (0 to 1, default 0.5) |

Colours: `colour`

### SvgPath

Vector path rendered from SVG data (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `svg-file` | Choice | 0 |  | Select the SVG file to use as a path source |
| `stretch-mode` | Choice | pStretchModeOptions [0] | original-size, maintain-aspect, stretch-to-fit, fill, only-reduce, only-increase | How the path is scaled to fit its bounds |
| `horizontal-justification` | Choice | pHorizontalJustificationOptions [0] | left, center, right | Horizontal alignment of the path within its bounds |
| `vertical-justification` | Choice | pVerticalJustificationOptions [0] | top, center, bottom | Vertical alignment of the path within its bounds |
| `stretch-horizontal` | Toggle |  |  | Use width instead of height as the reference for percentage values |
| `corner-radius` | Number |  |  | Corner radius for rounding path corners in pixels or percentage (0 = sharp corners) |
| `line-width` | Number |  |  | Width of the outline stroke in pixels or percentage |
| `end-cap` | Choice | pEndCapOptions [0] | butt, square, rounded | End cap style for open path segments |
| `joint-style` | Choice | pJointStyleOptions [0] | mitered, curved, beveled | Joint style where path segments meet |
| `dash-length` | Number |  |  | Length of each dash in pixels or percentage (0 = solid line) |
| `gap-length` | Number |  |  | Length of gap between dashes in pixels or percentage (0 = same as dash length) |
| `dash-offset` | Number |  |  | Offset to shift the dash pattern along the path in pixels or percentage (useful for animation) |
| `line-gradient` | Gradient |  |  | Gradient applied to the outline stroke |
| `fill-gradient` | Gradient |  |  | Gradient applied to the path fill |
| `outer-glow-radius` | Number |  |  | Blur radius for the outer glow effect |
| `outer-glow-spread` | Number |  |  | Spread distance for the outer glow effect |
| `outer-glow-opacity` | Number |  |  | Opacity of the outer glow (0 to 1) |
| `inner-glow-radius` | Number |  |  | Blur radius for the inner glow effect |
| `inner-glow-spread` | Number |  |  | Spread distance for the inner glow effect |
| `inner-glow-opacity` | Number |  |  | Opacity of the inner glow (0 to 1) |

Colours: `line`, `fill`, `outer-glow`, `inner-glow`

### PaletteColour

Swatch bound to a palette colour (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `target-colour` | Choice |  |  | Palette colour entry to write to |
| `colour-a` | Choice |  |  | Colour A for mix interpolation ($paletteName) |
| `colour-b` | Choice |  |  | Colour B for mix interpolation ($paletteName) |
| `mix` | Choice |  | GUI properties | Mix amount 0-1 between Colour A and Colour B |
| `red` | Choice |  | GUI properties | Red channel 0-1 (activates RGB mode) |
| `green` | Choice |  | GUI properties | Green channel 0-1 |
| `blue` | Choice |  | GUI properties | Blue channel 0-1 |
| `alpha` | Choice |  | GUI properties | Alpha channel 0-1 (works in any mode) |
| `hue` | Choice |  | GUI properties | Hue 0-1 (activates HSB mode) |
| `saturation` | Choice |  | GUI properties | Saturation 0-1 |
| `brightness` | Choice |  | GUI properties | Brightness 0-1 |

### ArtisticText

Styled display text with effects (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `text` | Text |  |  | Static text to display |
| `text-gradient` | Gradient |  |  | Gradient fill for the text |
| `text-outline-width` | Number |  |  | Outline stroke width (0 = none) |
| `text-outline-gradient` | Gradient |  |  | Gradient for the outline stroke |
| `text-outline-only` | Toggle |  |  | Stroke only, no fill (hollow text) |
| `text-shadow-x` | Number |  |  | Shadow X offset in pixels |
| `text-shadow-y` | Number |  |  | Shadow Y offset in pixels |
| `text-letter-spacing` | Number |  |  | Extra spacing between characters |
| `text-skew` | Number |  |  | Horizontal skew/shear amount |
| `justification` | Choice |  |  | Text alignment |
| `font` | Choice | 0 | fonts | Font file |
| `font-size` | Number |  |  | Font size in pixels |
| `stretch` | Toggle |  |  | Stretch font to component height |

Colours: `label-text`, `text-outline-color`, `text-shadow-color`

### Text

Text label, static or property driven (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `text` | Text |  |  | Static text to display |
| `justification` | Choice |  |  | Text alignment within the component bounds |
| `font` | Choice | 0 | fonts | Font file to use for the text |
| `font-size` | Number |  |  | Font size in pixels |
| `stretch` | Toggle |  |  | Stretch the font to fill the component height |
| `editable` | Toggle | false |  | Double-click the label to edit its text; the result is written back into this item's text property. Clicking away commits the edit. |

Colours: `label-background`, `label-outline`, `label-text`, `label-editing-background`, `label-editing-outline`, `label-editing-text`

## Controls

### Slider

Slider bound to a parameter (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this slider |
| `slider-type` | Choice | pSliderTypes [0] | auto, linear-horizontal, linear-vertical, rotary, rotary-horizontal-vertical, inc-dec-buttons | Slider style: auto, linear-horizontal, linear-vertical, rotary, rotary-horizontal-vertical, inc-dec-buttons |
| `slider-textbox` | Choice | pTextBoxPositions [2] | no-textbox, textbox-above, textbox-below, textbox-left, textbox-right | Position of the text box: no-textbox, above, below, left, right |
| `value` | Choice | 1 | GUI properties | Value to read or write the slider position |
| `value-sets-parameter` | Toggle |  |  | Use the value to set the parameter directly |
| `normalized` | Toggle |  |  | Output the slider position as a normalized 0-1 value |
| `min-value` | Number | 0 |  | Minimum slider range value |
| `max-value` | Number | 2 |  | Maximum slider range value |
| `interval` | Number | 0 |  | Step interval for the slider range |
| `modifier-snap` | Toggle |  |  | Snap to interval only when a modifier key is held |
| `suffix` | Text |  |  | Text suffix appended to the slider value display |
| `sensitivity` | Number | 200 |  | Mouse drag sensitivity in pixels per full range |
| `filmstrip` | Choice | 0 |  | Film strip image for custom slider appearance |
| `num-filmstrip-images` | Number | 0 |  | Number of frames in the film strip image |
| `image` | Choice | 0 |  | Image used for custom slider appearance (rotated or moved based on image-mode) |
| `image-mode` | Choice | pImageModes [0] | rotary, horizontal, vertical | How the image is rendered: rotary, horizontal, or vertical |
| `start-angle` | Number |  |  | Start angle in radians for rotary sliders |
| `disable-scroll-wheel` | Toggle |  |  | Disable mouse scroll wheel control of this slider |
| `alt-key-hides` | Toggle |  |  | Hide the slider when the Alt key is held down |
| `pass-mouse-clicks` | Toggle |  |  | Allow mouse clicks to pass through to components behind |
| `over-value` | Choice |  | GUI properties | Value set to 1 when the mouse is over the slider |
| `down-value` | Choice |  | GUI properties | Value set to 1 when the mouse is pressed on the slider |
| `arc-origin` | Choice | pArcOrigins [0] | auto, start, centre | Where the value arc starts: auto (from zero when the range crosses zero), start, or centre |
| `slider-textbox-mode` | Choice | pTextBoxModes [2] | value, name, name-value | What the text box shows: value, name, or name-value (the name, then the value while hovering or dragging) |
| `label-height` | Text |  |  | Height of the label in pixels (20) or as a percentage of the slider height (20%). The text is 80% of it |
| `label` | Text |  |  | Name shown in the text box when the slider is at rest. Empty uses the parameter name |
| `label-font` | Choice |  | fonts | Font file to use for the label text |

Colours: `slider-background`, `slider-thumb`, `slider-track`, `rotary-fill`, `rotary-outline`, `slider-text`, `slider-text-background`, `slider-text-highlight`, `slider-text-outline`

### ComboBox

Dropdown bound to a parameter (PGM fork, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this combo box |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### TextButton

Button with a text label (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this button |
| `text` | Text |  |  | Text label displayed on the button |
| `value` | Choice |  | GUI properties | Value to write to when the button is clicked |
| `onClick` | Choice |  |  | Trigger to fire when the button is clicked |
| `button-radio-group` | Number |  |  | Radio group ID so only one button in the group is active |
| `button-radio-value` | Number |  |  | Number written to the value output when this radio button is selected |

Colours: `button-color`, `button-on-color`, `button-off-text`, `button-on-text`

### ToggleButton

On/off toggle bound to a parameter (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `text` | Text |  |  | Text label displayed next to the toggle |
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this toggle button |
| `value` | Choice |  | GUI properties | Value to read or write the toggle state |
| `button-radio-group` | Number |  |  | Radio group ID so only one button in the group is active |
| `button-radio-value` | Number |  |  | Number written to the value output when this radio button is selected |

Colours: `toggle-text`, `toggle-tick`, `toggle-tick-disabled`

### Label

Text label (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `text` | Text |  |  | Static text content displayed in the label |
| `justification` | Choice |  |  | Text alignment within the label |
| `font-size` | Number |  |  | Font size in pixels |
| `editable` | Toggle |  |  | Allow the user to edit the label text by clicking |
| `parameter` | Choice |  | plugin parameters | Parameter to display and edit as text |
| `value` | Choice |  | GUI properties | Value to read or write the label text |

Colours: `label-background`, `label-outline`, `label-text`, `label-editing-background`, `label-editing-outline`, `label-editing-text`

### XYDragComponent

Two-parameter XY drag surface (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter-x` | Choice |  | plugin parameters | Parameter controlled by horizontal drag |
| `parameter-y` | Choice |  | plugin parameters | Parameter controlled by vertical drag |
| `parameter-z` | Choice |  | plugin parameters | Parameter controlled by the Z axis (mouse wheel) |
| `output-value-x` | Choice |  | GUI properties | Value to write the normalised X position to |
| `output-value-inverted-x` | Choice |  | GUI properties | Value to write the inverted X position to |
| `output-value-y` | Choice |  | GUI properties | Value to write the normalised Y position to |
| `output-value-inverted-y` | Choice |  | GUI properties | Value to write the inverted Y position to |
| `output-value-z` | Choice |  | GUI properties | Value to write the normalised Z position to |
| `output-value-inverted-z` | Choice |  | GUI properties | Value to write the inverted Z position to |
| `touched-value` | Choice |  | GUI properties | Value set to 1 while a drag handle is being touched |
| `touched-index` | Number |  |  | Index of the drag handle that reports touch state |
| `right-click` | Choice |  | plugin parameters | Parameter controlled by right-click drag |
| `wheel-parameter` | Choice |  | plugin parameters | Parameter controlled by mouse wheel |
| `xy-crosshair` | Choice |  | no-crosshair, vertical, horizontal, crosshair | Crosshair style: none, vertical, horizontal, or both |
| `xy-radius` | Number |  |  | Radius of the drag handle in pixels |
| `xy-sense-factor` | Number |  |  | Drag sensitivity multiplier |
| `xy-jump-to-click` | Toggle |  |  | Handle jumps directly to the click position |
| `double-click-resets` | Toggle |  |  | Double-click resets the handle to its default position |
| `menu-item-height` | Number |  |  | Height of items in the right-click context menu |

Colours: `xy-drag-handle`, `xy-drag-handle-ring`, `xy-drag-handle-outer-ring`, `xy-drag-handle-selected`, `xy-drag-handle-over`, `xy-horizontal`, `xy-horizontal-over`, `xy-vertical`, `xy-vertical-over`

### KeyboardComponent

On-screen MIDI keyboard (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `key-width` | Number |  |  | Width of each white key in pixels |
| `initial-lowest-key` | Number |  |  | Sets the initial lowest visible key |
| `edit-container-id` | Text |  |  | Container node id whose triggers this keyboard can edit (match the Trigger Bank Editor) |
| `edit-mode` | Toggle |  |  | Forces the edit zone on (edit-mode-value can also enable it) |
| `edit-mode-value` | Choice |  | GUI properties | Property that gates the edit zone, polled at 20Hz (or a literal 1/0) |
| `edit-zone-height` | Number |  |  | Height in pixels of the edit zone along the top of the keys (default 41) |
| `macro-panel-value` | Choice |  | GUI properties | Value that opens the panel-view overlay (1 = open). Also flipped by the corner button when no bypass-value is bound |
| `bypass-value` | Choice |  | GUI properties | Enable value flipped by the corner button (1 = active, 0 = bypassed); the glyph is lit while active and dimmed while bypassed |

Colours: `white-note-color`, `black-note-color`, `key-separator-line-color`, `mouse-over-color`, `key-down-color`, `text-label-color`, `edit-outline-color`, `edit-zone-hover-color`, `corner-button-color`, `corner-button-inactive-color`, `corner-button-background-color`

### DrumpadComponent

Grid of MIDI trigger pads (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `pad-columns` | Number | 3 |  | Number of pad columns in the grid |
| `pad-rows` | Number | 3 |  | Number of pad rows in the grid |
| `pad-root-note` | Number | 64 |  | MIDI note number for the first pad |
| `value-1` | Choice | 1 | GUI properties | Value set to 1 while pad 1 is held down |
| `value-2` | Choice | 1 | GUI properties | Value set to 1 while pad 2 is held down |
| `value-3` | Choice | 1 | GUI properties | Value set to 1 while pad 3 is held down |
| `value-4` | Choice | 1 | GUI properties | Value set to 1 while pad 4 is held down |
| `value-5` | Choice | 1 | GUI properties | Value set to 1 while pad 5 is held down |
| `value-6` | Choice | 1 | GUI properties | Value set to 1 while pad 6 is held down |
| `value-7` | Choice | 1 | GUI properties | Value set to 1 while pad 7 is held down |
| `value-8` | Choice | 1 | GUI properties | Value set to 1 while pad 8 is held down |
| `value-9` | Choice | 1 | GUI properties | Value set to 1 while pad 9 is held down |
| `value-10` | Choice | 1 | GUI properties | Value set to 1 while pad 10 is held down |
| `value-11` | Choice | 1 | GUI properties | Value set to 1 while pad 11 is held down |
| `value-12` | Choice | 1 | GUI properties | Value set to 1 while pad 12 is held down |
| `value-13` | Choice | 1 | GUI properties | Value set to 1 while pad 13 is held down |
| `value-14` | Choice | 1 | GUI properties | Value set to 1 while pad 14 is held down |
| `value-15` | Choice | 1 | GUI properties | Value set to 1 while pad 15 is held down |
| `value-16` | Choice | 1 | GUI properties | Value set to 1 while pad 16 is held down |
| `last-pad-value` | Choice | 1 | GUI properties | Value updated with the note number of the last pad triggered |
| `follows-clicked-value` | Choice | 1 | GUI properties | Value that enables tracking of mouse-clicked pads |
| `follows-played-value` | Choice | 1 | GUI properties | Value that enables tracking of MIDI-played pads |
| `mpc-style-pads` | Toggle |  |  | Order MIDI notes starting from the bottom row (MPC layout) |
| `invisible` | Toggle |  |  | Hide the drum pads visually while keeping them functional |

Colours: `drumpad-background`, `drumpad-fill`, `drumpad-outline`, `drumpad-down-fill`, `drumpad-down-outline`, `drumpad-touch`

### ListBox

Scrollable list of items (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `list-box-model` | Choice |  |  | Data model for the list. Choose parameter-list to display the parameter set in the parameter property |
| `parameter` | Choice |  | plugin parameters | Parameter to display when parameter-list is the model (also binds directly if set) |
| `font-size` | Number | 13.0 |  | Font size in pixels (parameter mode) |
| `row-height` | Number | 0.0 |  | Row height in pixels (0 = auto-size from font in parameter mode) |

Colours: `listbox-background-color`, `listbox-outline-color`, `listbox-text-color`, `scrollbar-thumb-color`, `scrollbar-track-color`

### PresetMenu

Browse, load and save presets (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `normal-image` | Choice | 0 |  | Image displayed in the default menu state |
| `menu-shown-image` | Choice | 0 |  | Image displayed when the menu is open |
| `extra-menu` | Choice | 0 | resource files | Text file with additional menu items appended to the preset list |
| `part-lock-file` | Choice | 0 | resource files | Text file listing branches and parameters to preserve when partLock is on |
| `part-lock-menu-item` | Text |  |  | Label for a checkable partLock toggle in the preset menu (leave empty to omit) |
| `mouse-value` | Choice |  | GUI properties | Value updated with the mouse interaction state |
| `load-delay-time` | Number |  |  | Delay in ms before loading the selected preset |
| `trigger-value` | Choice |  | GUI properties | Value that is pulsed when a preset is selected |
| `container-id` | Text |  |  | ID of the container View (e.g. the Utility Strip) that snapshots can store and recall when its Include tick is on. Leave empty to omit the item from the Snapshots > Include submenu. |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### SubPresetMenu

Browse and load sub presets for a panel or section (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `sub-preset-index` | Number |  |  | Sub-preset index for this preset menu |
| `presets-folder-name` | Text |  |  | Name of the folder where presets are stored |
| `preset-name` | Text |  |  | Default name for new presets |
| `extension` | Text |  |  | File extension for preset files |
| `parameters-file` | Choice | 0 | resource files | Text file listing parameters to include in presets |
| `randomize-parameters-file` | Choice | 0 | resource files | Text file listing parameters to randomize |
| `extra-menu` | Choice | 0 | resource files | Text file with additional menu items appended to the preset list |
| `include-samples` | Toggle |  |  | Include sample data when saving presets |
| `include-envelopes` | Toggle |  |  | Include envelope data when saving presets |
| `include-sequences` | Toggle |  |  | Include sequence data when saving presets |
| `sample-buffer` | Choice |  | RNBO buffers | RNBO buffer used for sample data in presets |
| `envelope-buffer` | Choice |  | RNBO buffers | RNBO buffer used for envelope data in presets |
| `midi-state-index` | Number |  |  | MIDI state index for sequence data in presets |
| `bank-name` | Text |  |  | Name of the preset bank |
| `normal-image` | Choice | 0 |  | Image displayed in the default menu state |
| `menu-shown-image` | Choice | 0 |  | Image displayed when the menu is open |
| `hide-manage-menu` | Toggle |  |  | Hide the manage presets submenu (save, rename, delete) |
| `show-randomize` | Toggle |  |  | Show the randomize option in the preset menu |
| `mouse-value` | Choice |  | GUI properties | Value updated with the mouse interaction state |
| `right-button-opens-menu` | Toggle |  |  | Right-click (and Ctrl-click) open the preset menu instead of loading the next preset |
| `load-delay-time` | Number |  |  | Delay in ms before loading the selected preset |
| `trigger-value` | Choice |  | GUI properties | Value that is pulsed when a preset is selected |
| `edit-value` | Choice |  | GUI properties | PGM value toggled (0/1) by the 'Edit [preset name]' menu item - use to show/hide an editor panel |
| `template-mode` | Toggle |  |  | Treat saved files as selective-load templates (guiNodes only, plus any parameters listed in parameters-file). Delegates loads to PresetManager's selective-merge machinery so the underlying preset's identity is preserved. include-samples / include-envelopes / include-sequences are silently ignored when this is on. |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### ImageButton

Button drawn from an image (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this button |
| `normal-image` | Choice | 0 |  | Image displayed in the default button state |
| `down-image` | Choice | 0 |  | Image displayed when the button is pressed |
| `over-image` | Choice | 0 |  | Image displayed when the mouse hovers over the button |
| `stretch-mode` | Choice | pStretchModeOptions [0] | original-size, maintain-aspect, stretch-to-fit, fill, only-reduce, only-increase | How the button image is scaled to fit its bounds |
| `horizontal-justification` | Choice | pHorizontalJustificationOptions [0] | left, center, right | Horizontal alignment of the button image |
| `vertical-justification` | Choice | pVerticalJustificationOptions [0] | top, center, bottom | Vertical alignment of the button image |
| `onClick` | Choice |  |  | Trigger to fire when the button is clicked |
| `onDown` | Choice |  |  | Trigger to fire when the button is pressed down |
| `onDoubleClick` | Choice |  |  | Trigger to fire when the button is double-clicked |
| `radio-button-parameter-index` | Number |  |  | If set (0 or greater), button acts as a radio button - down when attached parameter equals this index, clicking sets the parameter to this index |
| `momentary` | Toggle |  |  | Button only stays active while held down |
| `triggered-on-mouse-down` | Toggle |  |  | Fire the trigger on mouse down instead of mouse up |
| `pass-mouse-clicks` | Toggle |  |  | Allow mouse clicks to pass through to components behind |
| `pass-right-button-clicks` | Toggle |  |  | Allow right-button mouse clicks to pass through to components behind |
| `modifiers-ingnore-clicks` | Toggle |  |  | Block normal click when modifier keys are held, fire onClick via mouseDown instead |
| `drag-and-drop` | Toggle |  |  | Allow this button to be dragged onto other drag-and-drop enabled buttons (and accept drops) |
| `drag-and-drop-start-trigger` | Choice |  |  | Trigger fired when a drag begins from this button |
| `drag-and-drop-end-trigger` | Choice |  |  | Trigger fired when a drag from this button ends (dropped or cancelled) |
| `dropped-trigger` | Choice |  |  | Trigger fired when another image button is dropped onto this one |
| `value-sets-parameter` | Toggle |  |  | Use the value property to set the parameter directly |
| `value` | Choice |  | GUI properties | Value to read or write the button value |

### ImageRadioButton

Radio button group drawn from images (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this radio button |
| `property` | Choice |  | GUI properties | Value to read or write the radio button state |
| `button-radio-group` | Number |  |  | Radio group ID to link buttons together |
| `button-radio-value` | Number |  |  | Value this button represents in the radio group |
| `trigger-on-mouse-down` | Toggle |  |  | Fire the trigger on mouse down instead of mouse up |
| `momentary` | Toggle |  |  | Button only stays active while held down |
| `normal-image` | Choice | 0 |  | Image displayed in the default button state |
| `down-image` | Choice | 0 |  | Image displayed when the button is active or pressed |
| `over-image` | Choice | 0 |  | Image displayed when the mouse hovers over the button |
| `onClick` | Choice |  |  | Trigger to fire when the button is clicked |

### GlowingRadioButton

Radio button with a glow state (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer to read glow intensity from |
| `buffer-index` | Number |  |  | Index within the RNBO buffer to read |
| `parameter` | Choice |  | plugin parameters | Parameter to attach to this radio button |
| `property` | Choice |  | GUI properties | Value to read or write the radio button state |
| `button-radio-group` | Number |  |  | Radio group ID to link buttons together |
| `button-radio-value` | Number |  |  | Value this button represents in the radio group |
| `trigger-on-mouse-down` | Toggle |  |  | Fire the trigger on mouse down instead of mouse up |
| `momentary` | Toggle |  |  | Button only stays active while held down |
| `normal-image` | Choice | 0 |  | Image displayed in the default button state |
| `down-image` | Choice | 0 |  | Image displayed when the button is active or pressed |
| `over-image` | Choice | 0 |  | Image displayed when the mouse hovers over the button |
| `onClick` | Choice |  |  | Trigger to fire when the button is clicked |
| `glow-min` | Number |  |  | Minimum glow intensity (0 to 1) |
| `glow-max` | Number |  |  | Maximum glow intensity (0 to 1) |
| `do-click-value` | Choice |  | GUI properties | Property that simulates a click when it transitions from 0 to 1 |

### PopupMenu

Popup menu that sets a value or parameter from a list of options (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `label-file` | Choice | 0 |  | Text file containing a list of menu item labels |
| `label-text` | Text |  |  | Inline pipe-delimited list of menu labels (e.g. 'Low \| Medium \| High'). When a parameter is attached, items auto-map to sequential parameter values (item 1 -> value 0, item 2 -> value 1, etc.). Append '=N' to override with an explicit parameter value (e.g. 'Soft=0 \| Loud=64 \| Max=127'). Use '-' for a separator and '[Label \| Sub1 \| Sub2]' for submenus. Takes effect when label-file is empty. |
| `parameter` | Choice |  | plugin parameters | Parameter to control with menu selection |
| `item-trigger-1` | Choice |  |  | Trigger to fire when menu item 1 is selected |
| `item-trigger-2` | Choice |  |  | Trigger to fire when menu item 2 is selected |
| `item-trigger-3` | Choice |  |  | Trigger to fire when menu item 3 is selected |
| `item-trigger-4` | Choice |  |  | Trigger to fire when menu item 4 is selected |
| `item-trigger-5` | Choice |  |  | Trigger to fire when menu item 5 is selected |
| `item-trigger-6` | Choice |  |  | Trigger to fire when menu item 6 is selected |
| `item-trigger-7` | Choice |  |  | Trigger to fire when menu item 7 is selected |
| `item-trigger-8` | Choice |  |  | Trigger to fire when menu item 8 is selected |
| `item-trigger-9` | Choice |  |  | Trigger to fire when menu item 9 is selected |
| `item-trigger-10` | Choice |  |  | Trigger to fire when menu item 10 is selected |
| `item-trigger-11` | Choice |  |  | Trigger to fire when menu item 11 is selected |
| `item-trigger-12` | Choice |  |  | Trigger to fire when menu item 12 is selected |
| `item-trigger-13` | Choice |  |  | Trigger to fire when menu item 13 is selected |
| `item-trigger-14` | Choice |  |  | Trigger to fire when menu item 14 is selected |
| `item-trigger-15` | Choice |  |  | Trigger to fire when menu item 15 is selected |
| `item-trigger-16` | Choice |  |  | Trigger to fire when menu item 16 is selected |
| `item-trigger-17` | Choice |  |  | Trigger to fire when menu item 17 is selected |
| `item-trigger-18` | Choice |  |  | Trigger to fire when menu item 18 is selected |
| `item-trigger-19` | Choice |  |  | Trigger to fire when menu item 19 is selected |
| `item-trigger-20` | Choice |  |  | Trigger to fire when menu item 20 is selected |
| `menu-trigger` | Choice |  |  | Trigger to fire whenever any menu item is selected |
| `items-per-column` | Number |  |  | Number of items to show per column in the popup menu |
| `horizontal-justification` | Choice | pHorizontalJustificationOptions [0] | left, center, right | Horizontal alignment of the menu text |
| `value` | Choice |  | GUI properties | Value to read or write the menu selection value |
| `mouse-value` | Choice |  | GUI properties | Value updated with the mouse interaction state |
| `alt-param-1` | Choice |  | plugin parameters | Alternate parameter to control with menu selection |
| `alt-param-2` | Choice |  | plugin parameters | Second alternate parameter shown at the end of the menu |
| `alt-param-3` | Choice |  | plugin parameters | Third alternate parameter shown at the end of the menu |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### EnvelopeEditor

Breakpoint editor for envelope shapes (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `RNBO-buffer` | Choice |  | envelopes | Envelope buffer to edit |
| `line-width` | Number |  |  | Width of the envelope line in pixels |
| `handle-size` | Number |  |  | Size of the envelope handles in pixels |
| `playhead-size` | Number |  |  | Size of the playhead indicator in pixels |
| `line-width-min` | Number |  |  | Minimum line width when the component is resized |
| `line-width-max` | Number |  |  | Maximum line width when the component is resized |
| `handle-size-min` | Number |  |  | Minimum handle size when the component is resized |
| `handle-size-max` | Number |  |  | Maximum handle size when the component is resized |
| `playhead-size-min` | Number |  |  | Minimum playhead size when the component is resized |
| `playhead-size-max` | Number |  |  | Maximum playhead size when the component is resized |
| `Playhead-meter-buffer` | Choice |  | RNBO buffers | RNBO buffer to read the playhead position from |
| `Playhead-meter-index` | Number |  |  | Index within the playhead buffer to read |
| `playhead-refresh-hz` | Number |  |  | Refresh rate of the playhead indicator in Hz |
| `playhead-position-value` | Choice |  | GUI properties | Property to read the playhead position from (0..1 = x on the curve). Takes priority over the RNBO meter buffer. Bind to the same property as an Mseg's playhead-position-value to follow that Mseg's input. |
| `buffer-to-image` | Toggle |  |  | Cache the envelope to an image for better performance |
| `presets` | Text |  |  | Comma-separated preset columns, cycled by the panel's Preset submenu / Option-click. Column N is preset N across the panel |
| `interpolation-mode-default` | Choice | pInterpolationModes [0] | monotone-cubic, curved, linear, stepped | Default interpolation mode, used when a preset carries no interpolation-mode attribute |

Colours: `line`, `line-over`, `handle-normal`, `handle-normal-outline`, `handle-down`, `handle-down-outline`, `handle-over`, `handle-over-outline`, `playhead`, `record-armed`

### ADSREditor

Draggable attack, decay, sustain and release envelope with shape controls bound to parameters (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `attack-parameter` | Choice |  | plugin parameters | Parameter driven by the attack handle |
| `decay-parameter` | Choice |  | plugin parameters | Parameter driven by the decay handle |
| `sustain-parameter` | Choice |  | plugin parameters | Parameter driven by the sustain handle |
| `release-parameter` | Choice |  | plugin parameters | Parameter driven by the release handle |
| `attack-curve-parameter` | Choice |  | plugin parameters | Parameter driven by dragging the attack line (0.5 = linear) |
| `decay-curve-parameter` | Choice |  | plugin parameters | Parameter driven by dragging the decay line (0.5 = linear) |
| `release-curve-parameter` | Choice |  | plugin parameters | Parameter driven by dragging the release line (0.5 = linear) |
| `max-attack` | Number | 5 |  | Value at the Attack output when the attack handle is fully right |
| `max-decay` | Number | 5 |  | Value at the Decay output when the decay handle is fully right |
| `max-release` | Number | 5 |  | Value at the Release output when the release handle is fully right |
| `line-width` | Number | 2 |  | Width of the envelope line in pixels |
| `node-size` | Number | 10 |  | Size of the draggable nodes in pixels |
| `<stage>-default (attack, decay, sustain, release, attack-curve, decay-curve, release-curve)` | Number | foleys::ADSRComponent::fallbackDefaults [(size_t) s.stage] |  |  |
| `attack-value` | Choice |  | GUI properties | Value written with the attack level (0 to max-attack) |
| `decay-value` | Choice |  | GUI properties | Value written with the decay level (0 to max-decay) |
| `sustain-value` | Choice |  | GUI properties | Value written with the sustain level (0 to 1) |
| `release-value` | Choice |  | GUI properties | Value written with the release level (0 to max-release) |
| `attack-curve-value` | Choice |  | GUI properties | Value written with the attack curve (-1 to 1, 0 = linear) |
| `decay-curve-value` | Choice |  | GUI properties | Value written with the decay curve (-1 to 1, 0 = linear) |
| `release-curve-value` | Choice |  | GUI properties | Value written with the release curve (-1 to 1, 0 = linear) |

Colours: `line`, `line-over`, `fill`, `handle`, `handle-over`

### ParameterLabel

Label showing and editing a parameter's value (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `text` | Text |  |  | Static text to display as the label |
| `parameter` | Choice |  | plugin parameters | Parameter whose value or name is displayed |
| `justification` | Choice |  |  | Text alignment within the label bounds |
| `font` | Choice | 0 | fonts | Font file to use for the label text |
| `font-size` | Number |  |  | Font size in pixels |
| `stretch` | Toggle |  |  | Stretch the font to fill the label height |
| `editable` | Toggle |  |  | Allow the user to edit the label text |
| `single-click` | Toggle |  |  | Enter edit mode on a single click instead of double click |
| `pass-mouse-clicks` | Toggle |  |  | Allow mouse clicks to pass through to components behind |
| `value` | Choice |  | GUI properties | Value to read or write the label value |
| `value-only` | Toggle |  |  | Display only the value, hiding the label text |
| `value-file` | Choice | 0 |  | Text file containing a list of display values |
| `value-banks` | Toggle |  |  | Value file contains multiple banks selected by label-parameter |
| `value-scale` | Choice | pValueScales [0] | linear, X^2, X^3, X^2 inverted, X^3 inverted | Scaling curve applied when selecting from the value list |
| `label-file` | Choice | 0 |  | Text file containing a list of display labels |
| `label-parameter` | Choice |  | plugin parameters | Parameter used to select which label to display |
| `custom-label` | Toggle |  |  | Use custom formatting for the parameter value display |
| `decimal-places` | Number |  |  | Number of decimal places shown for numeric values |
| `prefix` | Text |  |  | Text prepended before the displayed value |
| `postfix` | Text |  |  | Text appended after the displayed value |
| `strip-trailing-zeros` | Toggle |  |  | Remove trailing zeros from numeric values |
| `upper-case-label` | Toggle |  |  | Display the label text in upper case |
| `upper-case-value` | Toggle |  |  | Display the value text in upper case |
| `hide-value` | Toggle |  |  | Hide the value text, showing only the label |
| `hide-label` | Toggle |  |  | Hide the label text, showing only the value |

Colours: `label-background`, `label-outline`, `label-text`, `label-editing-background`, `label-editing-outline`, `label-editing-text`, `label-highlight-background`, `label-caret`

### MouseArea

Invisible region that turns mouse gestures into values and triggers (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `expression-1` | Text |  |  | Expression evaluated for the first output |
| `expression-2` | Text |  |  | Expression evaluated for the second output |
| `expression-3` | Text |  |  | Expression evaluated for the third output |
| `expression-4` | Text |  |  | Expression evaluated for the fourth output |
| `output-value-1` | Choice |  | GUI properties | Value to write the first output to |
| `output-value-2` | Choice |  | GUI properties | Value to write the second output to |
| `output-value-3` | Choice |  | GUI properties | Value to write the third output to |
| `output-value-4` | Choice |  | GUI properties | Value to write the fourth output to |
| `slider-x-value` | Choice |  | GUI properties | Value that drives the horizontal slider position |
| `slider-y-value` | Choice |  | GUI properties | Value that drives the vertical slider position |
| `slider-x-default` | Number |  |  | Default value for the horizontal slider (0 to 1) |
| `slider-y-default` | Number |  |  | Default value for the vertical slider (0 to 1) |
| `slider-x-sensitivity` | Number |  |  | Mouse sensitivity for the horizontal axis |
| `slider-y-sensitivity` | Number |  |  | Mouse sensitivity for the vertical axis |
| `sider-dont-clip` | Toggle |  |  | Allow slider values to exceed the 0 to 1 range |
| `slider-y-uses-both-axis` | Toggle |  |  | Allow dragging on both axes simultaneously |
| `unbounded-movement` | Toggle |  |  | Allow dragging beyond the component bounds |
| `enabled` | Choice |  | GUI properties | Value that enables or disables the mouse area |

### PropertyChooser

Menu to write to property (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `target-mode` | Choice | pTargetModeOptions[0] | parameter, menu | parameter = curated parameter-id list (default); menu = entries from the definitions string. Menu mode also requires definitions to be non-empty. |
| `definitions` | Text |  |  | Menu-mode entries, pipe-delimited '[Long--Short] [value]', e.g. 'Fast--F [0.0] \| Slow--S [1.0]'. The value is written verbatim into the destination property (any string). Long shows in the popup, short in the box; omit '--' for one name. An entry of only dashes ('--') inserts a popup separator and takes no slot. Only used when target-mode = menu. |
| `destination-uid` | Choice |  |  | Target node UID - the destination that will receive the chosen value |
| `destination-property` | Choice | parameter |  | Property on the destination node to write the chosen value into |
| `raw-value` | Choice |  | GUI properties | Magic-state path that will receive the selected item index (one-way output) |
| `panel-container-id` | Text |  |  | Parameter mode only. Container View id whose child panel groups populate submenus. Empty = flat list from parameter_property_parameters_txt only. |
| `destination-min` | Choice |  | GUI properties | Parameter mode only. PGM value receiving the selected parameter's effective min (denormalised). Refreshed at 4Hz while either min or max is set. |
| `destination-max` | Choice |  | GUI properties | Parameter mode only. PGM value receiving the selected parameter's effective max (denormalised). Menu-bound macro = N-1; other targets = parameter's denormalised max. |
| `short-labels` | Toggle | false |  | Display the short name in the combo's selected-item text and the fallback label. Popup items always show the long name for readability. |
| `upper-case-label` | Toggle | false |  | Uppercase the display label. Popup items and the written value are unaffected. No effect under a look-and-feel that already uppercases in its draw path. |
| `include-in-panel-menu` | Toggle | false |  | Surface this chooser as a submenu in DragToReorder's panel context menu. Inert here - the overlay reads the node passively. Menu mode only; parameter-mode choosers are ignored by the overlay. |
| `justification` | Choice |  |  | Alignment of the display label within the component bounds |
| `font` | Choice |  | fonts | Font file for the display label |
| `font-size` | Number |  |  | Display label font size in pixels. 0 or empty = font default. |
| `stretch` | Toggle |  |  | Stretch the display label's font to fill the component height (overrides font-size) |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### ParamPropDragAndDrop

Drag and drop source for parameter and property assignment (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `destination-uid` | Choice |  |  | Target node UID - the destination that will receive the dropped parameter id |
| `destination-property` | Choice | parameter |  | Property on the destination node to write the parameter id into |
| `destination-min` | Choice |  | GUI properties | PGM value receiving the assigned parameter's effective min (denormalised). |
| `destination-max` | Choice |  | GUI properties | PGM value receiving the assigned parameter's effective max (denormalised). Menu-bound macro = N-1; other targets = parameter's denormalised max. |
| `definitions` | Text |  |  | Translation map. When non-empty, dropped parameter ids are mapped through it before the write and only mapped parameters highlight as drop targets. Grammar 'Long--Short [value] {param1, param2}' - the same string a menu's definitions can use (Long--Short show there, braces are ignored by it). Entries without braces are menu-only. 'path' loads the string from that magic-state value, e.g. 'system:expression_names'. Empty = plain parameter assign. |
| `placeholder` | Text | --- |  | Text shown when no parameter is assigned |
| `dragger-icon-line-width` | Text | 1.0 |  | Stroke width (px) shared by the dragger crosshair and circle |
| `dragger-icon-padding` | Text | 0 |  | Inset (px) of the dragger icon from the component bounds, all sides |
| `dragger-icon-distance` | Text | 0 |  | Gap (px) between the dragger icon column and the label |
| `short-labels` | Toggle | false |  | Display the short name from parameter_property_parameters_txt instead of the parameter's full display name |

Colours: `label-background`, `label-text`, `label-outline`, `dragger-icon`

### PropertyControl

Slider, menu or toggle button that outputs a value (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `control-type` | Choice | pControlTypeOptions [1] | menu, slider, button, carousel | Selects the visible widget: menu, slider, button, or carousel (a menu with - and + step buttons) |
| `target-value` | Choice |  | GUI properties | Outputs the contol's value |
| `control-value` | Choice |  | GUI properties | Outputs the raw widget state (0-based menu index / slider value / 0 or 1 for button) |
| `parameter` | Choice |  | plugin parameters | Bind to a macro param so this control is captured by snapshots. Empty = stored in the node |
| `default` | Number |  |  | Initial value seed when property-variable is empty; also the slider double-click reset value |
| `presets` | Text |  |  | Comma-separated preset columns, cycled by the panel's Preset submenu / Option-click. Column N is preset N across the panel; each holds a value, optionally 'Name[value]' with the value in the bracket and name outside, same as 'definitions' (e.g. 'Fast Arp[1.0],Slow Arp[0.2]'). Bare values work too and fall back to 'Preset N' in the menu. Leave empty to exclude this control from presets. Macro-bound controls only - the value is applied to the bound parameter |
| `stretch-mode` | Choice | pStretchModeOptions [0] | original-size, maintain-aspect, stretch-to-fit, fill, only-reduce, only-increase | How the button images fit the control: keep their size, scale to fit, stretch or fill (button mode) |
| `horizontal-justification` | Choice | pHorizontalJustOptions [0] | left, center, right | Horizontal alignment within container bounds. A carousel with 'outside' buttons always centres its label |
| `vertical-justification` | Choice | pVerticalJustOptions [0] | top, center, bottom | Vertical alignment within container bounds |
| `definitions` | Text |  |  | Pipe-delimited menu entries in '[Long--Short] [value]' format, e.g. 'Big Animals--Big [0] \| Small Animals--Sml [2]'. The long name shows in the popup, the short name in the box; omit '--' to use one name for both. Omit '[value]' and the entry takes its 0-based slot index, so 'A \| B \| C' equals 'A [0] \| B [1] \| C [2]'. An entry of only dashes ('--') inserts a popup separator and takes no slot (menu and carousel modes). In button mode the first two entries supply the off and on values in that order, e.g. 'Off [1] \| On [0]'; labels are unused and further entries are ignored. Empty = the implicit 'Off [0] \| On [1]'. 'default' matches a value in menu, carousel and button modes |
| `menu-order` | Choice | pMenuOrderOptions [0] | normal, reversed | Popup display order (menu and carousel modes). 'reversed' lists the last definition at the top, e.g. a transpose menu running high-to-low down the screen. Display only - entry indices, carousel stepping, macro values, presets and automation are unaffected |
| `carousel-button-position` | Choice | pCarouselButtonPositionOptions [1] | start, outside, end | Where the step buttons sit (carousel mode): 'start' puts both before the label, 'outside' one on each side, 'end' both after it |
| `carousel-button-style` | Choice | pCarouselButtonStyleOptions [1] | plus-minus, chevrons | Step button glyphs (carousel mode): 'chevrons' draws < and >, 'plus-minus' draws - and + |
| `line-width` | Number | toybox::carouselDefaultLineWidth |  | Glyph line width as a percentage of the step button size (carousel mode), at least 1 pixel. Values above 25 have no further effect |
| `wraps` | Toggle | false |  | Stepping past the last entry returns to the first and vice versa (carousel mode). Off = the buttons stop and dim at the ends. Option/Alt-click steps by 10, stopping at the ends or wrapping the same way |
| `slider-type` | Choice | pSliderTypeOptions [0] | auto, linear-horizontal, linear-vertical, rotary, rotary-horizontal-vertical, inc-dec-buttons | Slider style (slider mode) |
| `slider-textbox` | Choice | pSliderTextBoxOptions [2] | no-textbox, textbox-above, textbox-below, textbox-left, textbox-right | Slider value-text position (slider mode) |
| `min-value` | Number | 0 |  | Slider range minimum (slider mode) |
| `max-value` | Number | 1 |  | Slider range maximum (slider mode) |
| `interval` | Number | 0 |  | Slider step interval, 0 = continuous (slider mode) |
| `filmstrip` | Choice | 0 |  | Slider filmstrip skin (slider mode) |
| `num-filmstrip-images` | Number | 0 |  | Filmstrip frame count (slider mode) |
| `sensitivity` | Number | 200 |  | Mouse drag sensitivity in pixels per full range (slider mode) |
| `arc-origin` | Choice | pArcOriginOptions [0] | auto, start, centre | Where the value arc starts: auto (from zero when the range crosses zero), start, or centre (slider mode) |
| `slider-textbox-mode` | Choice | pTextBoxModeOptions [2] | value, name, name-value | What the text box shows: value, name, or name-value (the name, then the value while hovering or dragging) (slider mode) |
| `label-height` | Text |  |  | Height of the label in pixels (20) or as a percentage of the control height (20%). The text is 80% of it |
| `label` | Text |  |  | Name shown in the slider's text box at rest, and beside the button (slider and button modes) |
| `label-font` | Choice |  | fonts | Font file to use for the label text |
| `label-justification` | Choice | pLabelJustOptions [0] | left, right | Button label position: left starts at the left edge, right sits next to the button (button mode) |
| `normal-image` | Choice | 0 |  | Button idle-state image (button mode) |
| `down-image` | Choice | 0 |  | Button pressed-state image (button mode) |
| `over-image` | Choice | 0 |  | Button hover-state image (button mode) |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`, `carousel-button-background`, `carousel-button-icon`, `button-label`, `button-off`, `button-on`, `button-accent`, `slider-background`, `slider-thumb`, `slider-track`, `rotary-fill`, `rotary-outline`, `slider-text`, `slider-text-background`, `slider-text-highlight`, `slider-text-outline`

## Meters & Plots

### Plot

Waveform or curve plot from a plot source (PGM fork, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `source` | Choice |  |  | Plot data source to visualise |
| `plot-decay` | Number |  |  | Decay factor for smoothing the plot over time |
| `line-width` | Number |  |  | Width of the plot line in pixels |
| `rounded-corners` | Toggle |  |  | Round the corners of the plot path |
| `plot-gradient` | Gradient |  |  | Gradient applied to the plot fill area |
| `scaled` | Toggle |  |  | Scale the plot inward to prevent thick lines from clipping |
| `always-plot` | Toggle |  |  | Continuously redraw the plot even when data hasn't changed |
| `always-plot-Hz` | Number |  |  | Refresh rate in Hz for continuous redrawing |
| `buffer-to-image` | Toggle |  |  | Render the plot to an offscreen image buffer for performance |
| `fill-upwards` | Toggle |  |  | Fill the area above the plot line instead of below |
| `fill-type` | Choice |  | downwards, upwards, centre | Fill direction: downwards, upwards, or centre |

Colours: `plot-color`, `plot-fill-color`, `plot-inactive-color`, `plot-inactive-fill-color`

### Meter

Level meter from a magic level source (PGM fork, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `source` | Choice |  |  | Level meter data source to display |
| `bar-corner` | Number |  |  | Corner radius for the meter bars in pixels |
| `peak-line-thickness` | Number |  |  | Thickness of the peak level indicator line |
| `horizontal-flip` | Toggle |  |  | Mirror the meter display horizontally |
| `vertical-flip` | Toggle |  |  | Mirror the meter display vertically |
| `refresh-rate-Hz` | Number |  |  | Refresh rate for the meter display in Hz |

Colours: `level-meter-background-color`, `bar-background-color`, `outline-color`, `bar-fill-color`, `tickmark-color`

### ImageMeter

Level meter drawn from a filmstrip, fed by a value or RNBO buffer (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `value` | Choice |  | GUI properties | Value that drives the meter level |
| `RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer to read the meter level from |
| `buffer-index` | Number |  |  | Index within the RNBO buffer to read |
| `filmstrip` | Choice | 0 |  | Filmstrip image used to display the meter level |
| `num-filmstrip-images` | Number | 0 |  | Number of frames in the filmstrip image |
| `output-value` | Choice |  | GUI properties | Value to write the current meter value to |
| `refresh-hz` | Number |  |  | Timer rate in Hz for writing the meter value out (default 60) |

### EQPlot

Frequency response curve for one filter band (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `plot-id` | Text |  |  | Unique ID for this EQ plot |
| `max-gain` | Number |  |  | Maximum gain displayed on the plot in dB |
| `frequency` | Number |  |  | Default centre frequency in Hz |
| `gain` | Number |  |  | Default gain in dB |
| `q` | Number |  |  | Default Q factor (resonance) |
| `mode` | Number |  |  | Default filter mode (e.g. peak, lowpass, highpass) |
| `frequency-parameter` | Choice |  | plugin parameters | Parameter that controls the centre frequency |
| `gain-parameter` | Choice |  | plugin parameters | Parameter that controls the gain |
| `q-parameter` | Choice |  | plugin parameters | Parameter that controls the Q factor |
| `mode-parameter` | Choice |  | plugin parameters | Parameter that controls the filter mode |
| `enable-parameter` | Choice |  | plugin parameters | Parameter that enables or disables this EQ band |
| `frequency-value` | Choice |  | GUI properties | Value that drives the centre frequency |
| `gain-value` | Choice |  | GUI properties | Value that drives the gain |
| `q-value` | Choice |  | GUI properties | Value that drives the Q factor |
| `mode-value` | Choice |  | GUI properties | Value that drives the filter mode |
| `enable-value` | Choice |  | GUI properties | Value that enables or disables this EQ band |
| `min-hpf-frequency` | Number |  |  | Minimum frequency for the high-pass filter in Hz |
| `max-lpf-frequency` | Number |  |  | Maximum frequency for the low-pass filter in Hz |

### EQSumPlot

Summed frequency response across bands (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `plot-id` | Text |  |  | Unique ID for this EQ sum plot |
| `max-gain` | Number |  |  | Maximum gain displayed on the plot in dB |
| `band<n>-mode` | Number |  |  | Filter mode for this EQ band |
| `band<n>-frequency-parameter` | Choice |  | plugin parameters | Parameter that controls this band's frequency |
| `band<n>-gain-parameter` | Choice |  | plugin parameters | Parameter that controls this band's gain |
| `band<n>-q-parameter` | Choice |  | plugin parameters | Parameter that controls this band's Q factor |
| `band<n>-mode-parameter` | Choice |  | plugin parameters | Parameter that controls this band's filter mode |
| `band<n>-enable-parameter` | Choice |  | plugin parameters | Parameter that enables or disables this EQ band |
| `band<n>-frequency-value` | Choice |  | GUI properties | Value that drives this band's frequency |
| `band<n>-gain-value` | Choice |  | GUI properties | Value that drives this band's gain |
| `band<n>-q-value` | Choice |  | GUI properties | Value that drives this band's Q factor |
| `band<n>-mode-value` | Choice |  | GUI properties | Value that drives this band's filter mode |
| `band<n>-enable-value` | Choice |  | GUI properties | Value that enables or disables this EQ band |
| `min-hpf-frequency` | Number |  |  | Minimum frequency for the high-pass filter in Hz |
| `max-lpf-frequency` | Number |  |  | Maximum frequency for the low-pass filter in Hz |

## Animation

### AnimateV1

Legacy property animator (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `trigger-value` | Choice |  | GUI properties | Value that triggers the animation when changed |
| `trigger-parameter` | Choice |  | plugin parameters | Parameter that triggers the animation when changed |
| `output-value` | Choice |  | GUI properties | Value to write the animated output value to |
| `output-value-inverted` | Choice |  | GUI properties | Value to write the inverted animated value to |
| `start` | Number |  |  | Starting value of the animation |
| `end` | Number |  |  | Ending value of the animation |
| `on-duration` | Number |  |  | Duration of the on/forward animation in milliseconds |
| `on-easing` | Choice | pEasingOptions [0] | linear, ease, easeIn, easeOut, easeInOut, easeOutBack, easeInOutCubic, bounce, spring, bezierPreset | Easing curve for the on/forward animation |
| `on-delay-ms` | Number |  |  | Delay before the on/forward animation starts in milliseconds |
| `off-duration` | Number |  |  | Duration of the off/reverse animation in milliseconds |
| `off-easing` | Choice | pEasingOptions [0] | linear, ease, easeIn, easeOut, easeInOut, easeOutBack, easeInOutCubic, bounce, spring, bezierPreset | Easing curve for the off/reverse animation |
| `off-delay-ms` | Number |  |  | Delay before the off/reverse animation starts in milliseconds |
| `on-bounce-count` | Number |  |  | Bounce count for the on/forward animation |
| `off-bounce-count` | Number |  |  | Bounce count for the off/reverse animation |
| `on-spring-frequency` | Number |  |  | Spring oscillation frequency for on animation (default 3.0) |
| `on-spring-attenuation` | Number |  |  | Spring attenuation (die-down speed) for on animation (default 3.0) |
| `off-spring-frequency` | Number |  |  | Spring oscillation frequency for off animation (default 3.0) |
| `off-spring-attenuation` | Number |  |  | Spring attenuation (die-down speed) for off animation (default 3.0) |
| `bezier-preset` | Choice | pBezierPresetOptions [0] | snappy, anticipate, easeInExpo, easeOutExpo, easeInOutExpo, easeInQuart, easeOutQuart, easeInOutQuart, easeInBack, easeInOutBack | Bezier curve preset (used when easing is set to bezierPreset) |
| `both-directions` | Toggle |  |  | Animate forward then immediately reverse in a single trigger |
| `loop` | Toggle |  |  | Loop the on animation continuously (stopped by enable value going to 0) |
| `midway-pause-duration` | Number |  |  | Duration to hold at the midway point in milliseconds (both-directions mode) |
| `trigger-threshold` | Number |  |  | Value threshold that triggers the animation |
| `off-triggers-animation` | Toggle |  |  | Trigger the reverse animation when value goes below threshold |
| `offset-start` | Number |  |  | Shift the value mapping so animation starts later within its duration |
| `start-from-current-value` | Toggle |  |  | Start the animation from the current output value |
| `end-at-current-value` | Toggle |  |  | Use the current trigger value as the animation end point |
| `retrigger-timer-hz` | Number |  |  | Rate in Hz to poll for trigger changes (use for parameters that change rapidly) |
| `retrigger-still-ms` | Number |  |  | Time in ms the trigger value must be still before the timer is restarted on next movement (default 50ms) |
| `dont-retrigger` | Toggle |  |  | Prevent the animation from retriggering while already running |
| `enabled` | Choice |  | GUI properties | Value that enables or disables the animation (also stops loop/ping-pong when it goes to 0) |
| `initialize-with-end-value` | Toggle |  |  | Initialize the output with the end value |
| `dont-init` | Toggle |  |  | Skip setting the output value on initialization |
| `smoothing` | Number |  |  | Output smoothing 0-1 (0 = none, 1 = approx 1 second) |

### Animate

Animate properties over time with easing (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `trigger-value` | Choice |  | GUI properties | Value that triggers the animation when changed |
| `trigger-parameter` | Choice |  | plugin parameters | Parameter that triggers the animation when changed |
| `output-value` | Choice |  | GUI properties | Value to write the animated output value to |
| `output-value-inverted` | Choice |  | GUI properties | Value to write the inverted animated value to |
| `start` | Number |  |  | Starting value of the animation |
| `end` | Number |  |  | Ending value of the animation |
| `on-duration` | Number |  |  | Duration of the on/forward animation in milliseconds |
| `on-easing` | Choice | pEasingOptions [0] | linear, ease, easeIn, easeOut, easeInOut, easeOutBack, easeInOutCubic, bounce, spring, bezierPreset | Easing curve for the on/forward animation |
| `on-delay-ms` | Number |  |  | Delay before the on/forward animation starts in milliseconds |
| `off-duration` | Number |  |  | Duration of the off/reverse animation in milliseconds |
| `off-easing` | Choice | pEasingOptions [0] | linear, ease, easeIn, easeOut, easeInOut, easeOutBack, easeInOutCubic, bounce, spring, bezierPreset | Easing curve for the off/reverse animation |
| `off-delay-ms` | Number |  |  | Delay before the off/reverse animation starts in milliseconds |
| `on-bounce-count` | Number |  |  | Bounce count for the on/forward animation |
| `off-bounce-count` | Number |  |  | Bounce count for the off/reverse animation |
| `on-spring-frequency` | Number |  |  | Spring oscillation frequency for on animation (default 3.0) |
| `on-spring-attenuation` | Number |  |  | Spring attenuation (die-down speed) for on animation (default 3.0) |
| `off-spring-frequency` | Number |  |  | Spring oscillation frequency for off animation (default 3.0) |
| `off-spring-attenuation` | Number |  |  | Spring attenuation (die-down speed) for off animation (default 3.0) |
| `bezier-preset` | Choice | pBezierPresetOptions [0] | snappy, anticipate, easeInExpo, easeOutExpo, easeInOutExpo, easeInQuart, easeOutQuart, easeInOutQuart, easeInBack, easeInOutBack | Bezier curve preset (used when easing is set to bezierPreset) |
| `both-directions` | Toggle |  |  | Animate forward then immediately reverse in a single trigger |
| `loop` | Toggle |  |  | Loop the on animation continuously (stopped by enable value going to 0) |
| `midway-pause-duration` | Number |  |  | Duration to hold at the midway point in milliseconds (both-directions mode) |
| `trigger-threshold` | Number |  |  | Value threshold that triggers the animation |
| `off-triggers-animation` | Toggle |  |  | Trigger the reverse animation when value goes below threshold |
| `offset-start` | Number |  |  | Shift the value mapping so animation starts later within its duration |
| `start-from-current-value` | Toggle |  |  | Start the animation from the current output value |
| `end-at-current-value` | Toggle |  |  | Use the current trigger value as the animation end point |
| `retrigger-timer-hz` | Number |  |  | Rate in Hz to poll for trigger changes (use for parameters that change rapidly) |
| `retrigger-still-ms` | Number |  |  | Time in ms the trigger value must be still before the timer is restarted on next movement (default 50ms) |
| `dont-retrigger` | Toggle |  |  | Prevent the animation from retriggering while already running |
| `enabled` | Choice |  | GUI properties | Value that enables or disables the animation (also stops loop/ping-pong when it goes to 0) |
| `initialize-with-end-value` | Toggle |  |  | Initialize the output with the end value |
| `dont-init` | Toggle |  |  | Skip setting the output value on initialization |
| `smoothing` | Number |  |  | Output smoothing 0-1 (0 = none, 1 = approx 1 second) |

## Utility

### WebBrowserComponent

Embedded web browser view (PGM fork)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `url` | Text |  |  | URL to load in the embedded web browser |

### Evaluate

Evaluate a maths expression over input values and write the result (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `expression` | Text |  |  | Math expression to evaluate (use a, b, c, d as input variables) |
| `input-a-value` | Choice |  | GUI properties | Value to read as input variable 'a' |
| `input-b-value` | Choice |  | GUI properties | Value to read as input variable 'b' |
| `input-c-value` | Choice |  | GUI properties | Value to read as input variable 'c' |
| `input-d-value` | Choice |  | GUI properties | Value to read as input variable 'd' |
| `output-value-1` | Choice |  | GUI properties | Value to write the first output result to |
| `bang-value-1` | Choice |  | GUI properties | Value pulsed to 1 then reset to 0 when the first output updates |
| `output-value-2` | Choice |  | GUI properties | Value to write the second output result to |
| `bang-value-2` | Choice |  | GUI properties | Value pulsed to 1 then reset to 0 when the second output updates |
| `output-value-inverted` | Choice |  | GUI properties | Value to write the inverted output result to |
| `input-a-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'a' |
| `input-b-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'b' |
| `input-c-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'c' |
| `input-d-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'd' |
| `output-parameter` | Choice |  | plugin parameters | Parameter to write the output result to |
| `enabled` | Choice |  | GUI properties | Value that enables or disables evaluation |
| `dont-init` | Toggle |  |  | Skip evaluating the expression on initialization |
| `only-input-a-hot` | Toggle |  |  | Only input A triggers evaluation; changes to B, C, D are ignored |
| `input-a-bangs` | Toggle |  |  | Input A only triggers on a rising edge (0 to positive transition) |

### Trigger

Fire actions when a value changes or crosses a threshold (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `trigger-value` | Choice |  | GUI properties | Value that activates this trigger when changed |
| `trigger-parameter` | Choice |  | plugin parameters | Parameter that activates this trigger when changed |
| `trigger-on` | Choice |  |  | Trigger to fire when the input goes above threshold |
| `trigger-off` | Choice |  |  | Trigger to fire when the input goes below threshold |
| `constant` | Number |  |  | Constant value written to the constant outputs on each edge |
| `output-value-on` | Choice |  | GUI properties | Value to write to when triggered on |
| `output-value-on-inverted` | Choice |  | GUI properties | Value to write the inverted value when triggered on |
| `output-value-on-constant` | Choice |  | GUI properties | Value to write the constant to when triggered on |
| `output-value-off` | Choice |  | GUI properties | Value to write to when triggered off |
| `output-value-off-inverted` | Choice |  | GUI properties | Value to write the inverted value when triggered off |
| `output-value-off-constant` | Choice |  | GUI properties | Value to write the constant to when triggered off |
| `output-value-toggle` | Choice |  | GUI properties | Value that toggles between 0 and 1 on each trigger |
| `output-value-toggle-inverted` | Choice |  | GUI properties | Value that toggles the inverted value on each trigger |
| `trigger-threshold` | Number |  |  | Value threshold that activates the trigger |
| `enabled` | Choice |  | GUI properties | Value that enables or disables the trigger |
| `dont-init` | Toggle |  |  | Skip firing the trigger on initialization |

### Clock

Square wave value clock at a set frequency (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `output-value` | Choice |  | GUI properties | Value to write the clock output value to |
| `output-value-on-inverted` | Choice |  | GUI properties | Value to write the inverted clock output to |
| `reset-value` | Choice |  | GUI properties | Value that resets the clock when changed |
| `frequency` | Choice |  | GUI properties | Clock frequency in Hz (literal number or value) |
| `enabled` | Choice |  | GUI properties | Value that enables or disables the clock |

### Delay

Delay a value change by a set time (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `input-value` | Choice |  | GUI properties | Value to read the input value from |
| `output-value` | Choice |  | GUI properties | Value to write the delayed output to |
| `delay-time-ms` | Number |  |  | Delay time in milliseconds |

### Hold

Hold a value for a set time before releasing (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `input-value` | Choice |  | GUI properties | Value to read the input value from |
| `output-value` | Choice |  | GUI properties | Value to write the held output to |
| `hold-time-ms` | Choice |  | GUI properties | Duration to hold the value in milliseconds (literal number or value) |
| `hold-value` | Number |  |  | Override value to output while holding (uses input value if empty) |
| `only-trigger` | Toggle |  |  | Output on rising edge only, then reset to 0 after hold time |

### Switch

Route one of several inputs to an output (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `index` | Choice |  | GUI properties | Index (1-8) selecting which input to pass through |
| `input-1-value` | Choice |  | GUI properties | Input 1 value source |
| `input-2-value` | Choice |  | GUI properties | Input 2 value source |
| `input-3-value` | Choice |  | GUI properties | Input 3 value source |
| `input-4-value` | Choice |  | GUI properties | Input 4 value source |
| `input-5-value` | Choice |  | GUI properties | Input 5 value source |
| `input-6-value` | Choice |  | GUI properties | Input 6 value source |
| `input-7-value` | Choice |  | GUI properties | Input 7 value source |
| `input-8-value` | Choice |  | GUI properties | Input 8 value source |
| `output-value` | Choice |  | GUI properties | Output value destination |
| `send-on-index-change` | Toggle | 0 |  | When enabled, changing the index sends the selected input's current value |
| `dont-init` | Toggle | 0 |  | When enabled, only outputs on value changes - not on GUI init |

### Smoother

Smooth value changes over time (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `input-value` | Choice |  | GUI properties | Value to read the input value from |
| `output-value` | Choice |  | GUI properties | Value to write the smoothed output to |
| `smooth-time-ms` | Number |  |  | Smoothing time in milliseconds |
| `smooth-time-value` | Choice |  | GUI properties | Value that dynamically controls the smoothing time |
| `up-ms` | Number |  |  | Additional smoothing time in ms when the value is rising |
| `up-value` | Choice |  | GUI properties | Value that dynamically controls the additional rise time |
| `down-ms` | Number |  |  | Additional smoothing time in ms when the value is falling |
| `down-value` | Choice |  | GUI properties | Value that dynamically controls the additional fall time |
| `refresh-hz` | Number |  |  | Refresh rate for the smoother output in Hz |
| `exponential` | Toggle |  |  | Use exponential smoothing instead of linear |
| `easing` | Choice | pEasingOptions[0] | linear, ease-in, ease-out, ease-in-out | Easing curve applied to the smoothing |

### Bang

Emit a one-shot pulse when triggered (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `input-value` | Choice |  | GUI properties | Input value to monitor for on/off transitions |
| `on-bang-value` | Choice |  | GUI properties | Value that pulses when input goes high |
| `off-bang-value` | Choice |  | GUI properties | Value that pulses when input goes low |
| `bang-time` | Number |  |  | Pulse duration in milliseconds |

### GuiLFO

Message-rate LFO writing to a property (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `output-value` | Choice |  | GUI properties | Value to write the LFO output value to |
| `waveform` | Choice | pWaveformOptions[0] | Sine, Triangle, Square, Saw Up, Saw Down, Sample And Hold, Random Walk | LFO waveform shape (sine, triangle, square, etc.) |
| `frequency` | Number |  |  | Oscillator frequency in Hz |
| `frequency-value` | Choice |  | GUI properties | Value that dynamically controls the LFO frequency |
| `min-value` | Number |  |  | Minimum output value of the LFO |
| `max-value` | Number |  |  | Maximum output value of the LFO |
| `phase-offset` | Number |  |  | Phase offset of the LFO waveform (0 to 1) |
| `refresh-hz` | Number |  |  | Refresh rate for the LFO output in Hz |
| `running-value` | Choice |  | GUI properties | Value that starts or stops the LFO |
| `reset-value` | Choice |  | GUI properties | Value that resets the LFO phase when changed |

### GuiProperty

Store a constant or state value in a named property (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `value` | Choice |  | GUI properties | Value to read or write the GUI property data |
| `ID` | Text |  |  | ID of the target component to modify |
| `property` | Text |  |  | Name of the style property to modify on the target component |
| `value-file` | Choice | 0 | resource files | Text file containing a list of possible values |
| `range-min` | Number |  |  | Minimum value of the property range |
| `range-max` | Number |  |  | Maximum value of the property range |
| `percent` | Toggle |  |  | Interpret the value as a percentage (0 to 100) |
| `enabled` | Choice |  | GUI properties | Value that enables or disables this GUI property |
| `layout-only` | Toggle |  |  | Use a faster, layout only mode (bypasses listener cascade, best for layout properties like flex-grow and max-height) |
| `defer-to-resize` | Toggle |  |  | Defer applying the value until the next editor resized() pass - coalesces this update into the same paint as a host-driven resize |
| `dont-init` | Toggle |  |  | Skip setting the property value on initialization |

### LoadXML

Load a GUI snippet into the tree at runtime (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `container-id` | Text |  |  | ID of the target container View to load XML into |
| `xml-file` | Choice | 0 | resource files | XML file in BinaryData to load into the container |
| `load-value` | Choice |  | GUI properties | Rising edge (< 0.5 to >= 0.5) clears the container and loads the XML |
| `clear-value` | Choice |  | GUI properties | Rising edge (< 0.5 to >= 0.5) clears the container without loading |
| `fast-load` | Toggle | 0 |  | Use full tree swap for faster load (rebuilds entire GUI). Off uses incremental add (slower but lighter) |

### SetParameter

Write a value to a plugin parameter (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `parameter` | Choice |  | plugin parameters | Parameter to set when triggered |
| `parameter-value` | Choice |  | GUI properties | Value that is written to the parameter |
| `enable-value` | Choice |  | GUI properties | Value that enables or disables the parameter setting |
| `mode` | Choice | pSettingModeOptions [0] | always, switched, triggered-on, triggered-off | When to set the parameter: always, switched, triggered-on, or triggered-off |
| `automatable` | Toggle | Wrap parameter changes in begin/end gesture calls for host automation recording |  |  |

### Setting

Persist a value in the application settings (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `value-to-store` | Choice |  | GUI properties | Value that is persisted as a setting across sessions |
| `initialize` | Number |  |  | Initial value for the setting |
| `on-change-trigger` | Choice |  |  | Trigger to fire when the setting value changes |

### WindowResizer

Resize the plugin window to preset sizes (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `trigger-value` | Choice |  | GUI properties | Value that triggers a window resize when changed |
| `width-value` | Choice |  | GUI properties | Value that receives the current window width |
| `height-value` | Choice |  | GUI properties | Value that receives the current window height |
| `width-offset` | Text |  |  | Offset added to the window width in pixels |
| `height-offset` | Text |  |  | Offset added to the window height in pixels |
| `width-scale` | Text |  |  | Scale factor applied to the window width |
| `height-scale` | Text |  |  | Scale factor applied to the window height |
| `use-default-size` | Toggle |  |  | Use the default window size defined in the plugin |

### Tooltips

Tooltip display window for the GUI (Toybox, advanced (hidden from user add menus))

### Keys

Trigger actions from computer keyboard keys (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `control-key-value` | Choice |  | GUI properties | Value to write the Control key state to (0/1) |
| `option-key-value` | Choice |  | GUI properties | Value to write the Option/Alt key state to (0/1) |
| `command-key-value` | Choice |  | GUI properties | Value to write the Command/Win key state to (0/1) |
| `shift-key-value` | Choice |  | GUI properties | Value to write the Shift key state to (0/1) |
| `up-key-value` | Choice |  | GUI properties | Value to write the Up arrow key state to (0/1) |
| `down-key-value` | Choice |  | GUI properties | Value to write the Down arrow key state to (0/1) |
| `left-key-value` | Choice |  | GUI properties | Value to write the Left arrow key state to (0/1) |
| `right-key-value` | Choice |  | GUI properties | Value to write the Right arrow key state to (0/1) |
| `escape-key-value` | Choice |  | GUI properties | Value to write the Escape key state to (0/1) |
| `tab-key-value` | Choice |  | GUI properties | Value to write the Tab key state to (0/1) |
| `backspace-key-value` | Choice |  | GUI properties | Value to write the Backspace key state to (0/1) |
| `space-key-value` | Choice |  | GUI properties | Value to write the Space key state to (0/1) |
| `key-code` | Choice |  | GUI properties | JUCE key code to watch (literal number or value). 0 = disabled. |
| `key-code-value` | Choice |  | GUI properties | Value to write the watched key code's state to (0/1) |
| `consume-keys` | Toggle | false |  | Swallow watched keys to prevent the system beep / propagation (standalone only) |
| `poll-rate` | Choice |  | GUI properties | Poll rate in Hz (literal number or value) - default 30 |
| `enabled` | Choice |  | GUI properties | Value that enables or disables polling |

### SystemInfoLabel

Label showing host, OS and build information (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `justification` | Choice |  |  | Text alignment within the label bounds |
| `font` | Choice | 0 | fonts | Font file to use for the label text |
| `font-italic` | Choice | 0 | fonts | Italic font file to use for the label text |
| `font-size` | Number |  |  | Font size in pixels |
| `upper-case-label` | Toggle |  |  | Display the label text in upper case |
| `stretch` | Toggle |  |  | Stretch the font to fill the component height |
| `value-source` | Choice | pLabelSources [0] | current-preset, current-sub-preset, current-sample, current-sequence, version-number, sample-rate, osc-port, meter-value | Source of the label data to display |
| `sample-buffer` | Choice |  | RNBO buffers | RNBO buffer to read label data from |
| `midi-state-index` | Number |  |  | MIDI state index to read label data from |
| `sub-preset-index` | Number |  |  | Sub-preset index to read label data from |
| `meter-buffer` | Choice |  | RNBO buffers | RNBO buffer to read meter values from |
| `meter-index` | Number |  |  | Index within the meter buffer to read |
| `meter-decimal-places` | Number |  |  | Number of decimal places for meter value display |
| `pass-mouse-clicks` | Toggle |  |  | Allow mouse clicks to pass through to components behind |

Colours: `label-background`, `label-outline`, `label-text`, `label-editing-background`, `label-editing-outline`, `label-editing-text`, `preset-text-normal`, `preset-text-italic`

### DragToReorder

Container toolkit for reorderable panels with add and preset menus (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `container-id` | Text |  |  | ID of the container View whose visible children will be reordered |
| `handle-position` | Choice | pHandlePositionOptions[0] | top, bottom, left, right | Which edge of each child acts as the drag handle |
| `handle-size` | Number | 24 |  | Thickness of the handle strip in pixels |
| `handle-drag-band` | Number | 0 |  | Width in pixels of a fixed drag region centred on each handle's long axis. Left-clicks inside it drag the panel; left-clicks on the rest of the handle open the context menu targeted at that panel. 0 makes the whole handle drag (no left-click menu zones). A band wider than the handle also drags the whole handle. |
| `seam-click-band` | Number | 14 |  | Width in pixels, measured inward from each panel's flex-axis edge, of the click band that opens a positioned-insert menu in the inter-panel padding gap. Set it to the container's panel padding value so adjacent panels' bands meet at the shared edge and span the whole gap. 0 disables seam clicks (only real background opens the positioned menu). Only active when enable-add is on. |
| `drag-ghost-corner-radius` | Number | 0 |  | Corner radius applied to the drag ghost in pixels |
| `drag-ghost-opacity` | Number | 0.6 |  | Opacity of the drag ghost (0..1) |
| `insert-bar-thickness` | Number | 3 |  | Thickness of the insert-bar drop indicator in pixels |
| `insert-bar-padding` | Number | 0 |  | Padding in pixels at each end of the insert-bar for a bit of air |
| `hover-bar-opacity` | Number | 0 |  | Opacity of the hover indicator drawn over the drag zone (0..1, 0 = off) |
| `hover-bar-padding` | Number | 0 |  | Padding in pixels at each end of the hover indicator |
| `hover-bar-distance` | Number | 0 |  | Distance in pixels from the closest edge of the kid to the hover indicator |
| `hover-bar-corner-radius` | Number | 0 |  | Corner radius applied to the hover indicator in pixels |
| `constrain-drag-ghost` | Toggle | false |  | If enabled, the drag ghost is constrained to slide only along the container's flex direction |
| `drag-ghost-paint-unclipped` | Toggle | true |  | If enabled, the drag ghost can paint outside the overlay's bounds (recommended) |
| `dsp-block-id` | Text |  |  | Prefix for the DSP block id on a panel's direct child (e.g. \"dsp-block\" matches \"dsp-block[0]\"). Leave empty to disable RNBO slot sync. |
| `dsp-slot-parameter-id` | Text |  |  | Prefix for the RNBO slot parameter id (e.g. \"dsp-slot\" sets dsp-slot0, dsp-slot1, ...). Leave empty to disable RNBO slot sync. |
| `enable-edit-menu` | Toggle | false |  | If enabled, the context menu includes an Edit submenu: Cut / Copy / Paste / Duplicate, Delete / Delete All, and (when enable-bypass is also on) Bypass All / Enable All. Copy serialises the right-clicked kid's id-group to the system clipboard in snippet format (byte-compatible with snippet files and the bank editor's clipboard); Paste runs the full Add pipeline on the clipboard - id uniquification, UID/mseg remapping, macro allocation, [global] handling, rotating auto-colour - landing at the previewed seam/background position when one was clicked, after the right-clicked kid on a handle click, else appended. Cut is Copy then Delete; Duplicate is Copy+Paste in memory without touching the clipboard. Delete removes the right-clicked kid's id-group (MidiTrigger slots cleared in place); Delete All clears every slot and removes every non-MidiTrigger child. Cut / Copy / Duplicate / Delete grey when right-clicking the background; Paste greys when the clipboard isn't valid XML; Bypass All / Enable All grey when no panel is in the state they'd change. |
| `enable-reset` | Toggle | false |  | If enabled, the right-click context menu includes a Reset To Default item that walks the right-clicked node's subtree and resets all bound parameters to their default values. Disabled (greyed) when right-clicking the background. |
| `enable-visibility-menu` | Toggle | false |  | If enabled, the right-click context menu includes a Show section listing the container's direct-child Views, each toggling that View's visible property. When every context-menu feature is disabled the menu is suppressed entirely and right-clicks fall through to the underlying components. |
| `enable-add` | Toggle | false |  | If enabled, the right-click context menu includes an Add submenu populated by walking the snippet folder (set via snippet-folder). Selecting a file inserts its contents into the container, applying id uniquification, [global] companion handling, macro allocation for PropertyControls, and a rotating auto-colour for the snippet's Background. Insertion lands at the previewed seam/background position when one was clicked, after the right-clicked kid if a handle was hit, otherwise appended at the end. |
| `enable-colour` | Toggle | false |  | If enabled, the right-click context menu includes a Colour submenu listing the auto-colour palette. Selecting a colour writes it to the right-clicked kid's id-group (siblings sharing the same id, plus Background descendants), using the same ramp rule as the snippet auto-colour pass. Greyed when no kid was right-clicked. |
| `enable-position-menu` | Toggle | false |  | If enabled, the right-click context menu includes a Position submenu (grouped with Colour as a panel property) with Before Triggers / After Triggers / After Sequencers. Selecting one moves every MIDI object in the right-clicked panel into that band (A/B/C), preserving the objects' relative order; with reorder-midi-processing on, the slot positions then re-settle against the rest of the container. The band the panel's objects currently share is ticked. Greyed when the panel has no MIDI objects (LFO, Envelope, Generator, Mapper, Arpeggiator), or no kid was right-clicked. Intended to be used with reorder-midi-processing enabled. |
| `enable-preset` | Toggle | false |  | If enabled, the right-click context menu includes a Preset submenu, and Option-clicking a kid's handle cycles to its next preset (desktop / iPad-with-keyboard only). Presets are hard-coded per PropertyControl via a comma-separated 'presets' property - column N is \"preset N\" across the whole panel. Each column holds a value, optionally bracket-wrapped with a name outside, same convention as 'definitions' (e.g. \"Fast Arp[1.0],Slow Arp[0.2]\"); a values-only string works too and falls back to \"Preset 1/2/...\" in the menu. The panel's preset count comes from the first PropertyControl carrying presets, and submenu names from the first that labels any column; controls with no 'presets' property are left untouched, so fixed params like a CC number can sit in the same snippet. Greyed when the right-clicked panel carries no presets, or no kid was right-clicked. |
| `enable-bypass` | Toggle | false |  | If enabled, the right-click context menu includes a Bypass item, ticked while the panel is bypassed. Toggling swaps every whole-property occurrence of the framework enable value (panel:enable) in the right-clicked panel's subtree for a never-authored sentinel (panel:bypassed) and back, renames every exact-name 'parameter' property to 'parameter-bypassed' and back (releasing modulator bindings so a zeroed LFO doesn't pin its target parameter - the panel's own controls also unbind for the duration), and dims the whole panel to half opacity while bypassed (the opacity property is removed again on un-bypass, restoring the authored state). State lives entirely in the tree, so it persists with the preset. Also gates the Bypass All / Enable All commands in the Edit submenu (when enable-edit-menu is on). Greyed when the panel carries neither value, or no kid was right-clicked. Note: a bypassed panel saved via Save As... bakes the sentinel into the snippet. |
| `reorder-midi-processing` | Toggle | false |  | If enabled, after any reorder / add / clear the MIDI objects' position properties are rewritten so their processing order follows the panels' order in the container. One snippet = one panel; a panel's index in the container becomes its processing order. Operates per band (0-15, 16-31, 32-47): a node never leaves the band its current position sits in, objects that shared a position stay tied, gaps are removed (compacted to the band base), and anything past the 16th slot clips at the band top. Nodes (LFO, Envelope, Generator, Mapper, Arpeggiator) with no explicit position use their type default. Only the position property is written. |
| `snippet-folder` | Text |  |  | Subfolder name (under the plugin's standard user-data location) holding snippet XML files for the Add submenu. Empty disables the feature. Resolved the same way as the keyboard's Triggers folder. |
| `snippet-extension` | Text |  |  | Extension marker used by createFactorySnippets() to identify factory snippet files in BinaryData (e.g. \".panel\"). Matching files are unpacked into the snippet folder with their extension swapped to \".xml\" so the Add submenu picks them up. Empty disables factory-snippet unpacking; you can still ship a <snippet-folder>.zip in BinaryData and it'll unpack on first run regardless. |

Colours: `insert-bar`, `hover-bar`

### InputPort

Value input port for a panel snippet (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `name` | Text |  |  | Display name of this port on the parent View |
| `tooltip` | Text |  |  | Text shown when hovering this port on the canvas, inside or outside the View |
| `value` | Choice |  | GUI properties | The value this port carries into the View |
| `literal` | Text |  |  | Constant fed in from outside the View in place of a cable; the net name stays for the wiring inside |

### OutputPort

Value output port for a panel snippet (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `name` | Text |  |  | Display name of this port on the parent View |
| `tooltip` | Text |  |  | Text shown when hovering this port on the canvas, inside or outside the View |
| `value` | Choice |  | GUI properties | The value this port carries out of the View |

### NodeEditor

Editor for editing the nodes of the GUI tree and audio collections (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `container-id` | Text |  |  | ID of the container node (e.g. 'Triggers') whose MidiTrigger children will be edited. |
| `left-panel-width` | Number |  |  | Width in pixels of the left trigger list panel (default 220). |
| `close-panel-value` | Choice |  | GUI properties | Value set to 0 when the panel's close button is clicked. Leave unset to hide the button. |

Colours: `property-background`, `property-outline`, `property-text`, `property-disabled-text`, `property-remove-button`, `property-selected-background`

## MIDI

### MidiLearn

Legacy MIDI learn component (PGM fork, advanced (hidden from user add menus))

### MidiEditor

Piano roll editor for MIDI sequences (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `midi-state-index` | Number |  |  | MIDI state index this editor is connected to |
| `playhead-uid` | Choice |  | UIDs | UID of the playhead that drives this MIDI state |
| `number-of-expressions` | Number |  |  | Number of note expressions available in the editor |
| `expression-defaults` | Text |  |  | Default values for expressions, in a comma-delimited string, value range is 0-127 |
| `expression-select-value` | Choice |  | GUI properties | Value that the current note expression to be edited |
| `editor-bars-value` | Choice |  | GUI properties | Value that controls the number of bars in the editor |
| `editor-key-value` | Choice |  | GUI properties | Value that controls the musical key of the editor |
| `editor-scale-value` | Choice |  | GUI properties | Value that controls the musical scale of the editor |
| `editor-snap-enabled-value` | Choice |  | GUI properties | Value that toggles snap-to-grid in the editor |
| `scale-snap-enabled-value` | Choice |  | GUI properties | Value that enables or disables snap-to-scale across all edit operations (transform / move / spray) |
| `playback-enabled-value` | Choice |  | GUI properties | Value that enables or disables sequence playback |
| `panic-value` | Choice |  | GUI properties | Value that triggers an all-notes-off panic |
| `capture-value` | Choice |  | GUI properties | Value that triggers capture (replace mode) into this MIDI state |
| `capture-merge-value` | Choice |  | GUI properties | Value that triggers capture (merge mode) into this MIDI state |
| `capture-output-value` | Choice |  | GUI properties | Value that toggles whether capture records the input MIDI (false) or the post-MidiState output (true). Processor-level setting. |
| `capture-bars-value` | Choice |  | GUI properties | Value that controls how many bars are captured: 0, 1, 2, or 4 bars |
| `brush-triggers-sound-value` | Choice |  | GUI properties | Value that toggles sound playback when drawing notes |
| `current-tool-value` | Choice |  | GUI properties | Value that selects the active editor tool |
| `flash-preset-name-value` | Choice |  | GUI properties | Value that triggers a preset name flash on the editor |
| `disable-drag-and-drop-value` | Choice |  | GUI properties | Value that disables drag-and-drop in the editor |
| `convert-midi-files-value` | Choice |  | GUI properties | Value that triggers MIDI file conversion |
| `zoom-to-fit` | Toggle |  |  | Zoom the MIDI editor to fit its sequence |
| `zoom-to-fit-value` | Choice |  | GUI properties | Value that toggles zoom-to-fit in the editor |
| `corner-radius` | Number |  |  | Corner radius of the editor background in pixels |
| `note-corner-radius` | Number |  |  | Corner radius of the MIDI note rectangles in pixels |
| `alternating-grid` | Toggle |  |  | Use alternating colours for the grid rows |
| `lower-note-limit` | Number |  |  | Lowest visible MIDI note number in the editor |
| `uppper-note-limit` | Number |  |  | Highest visible MIDI note number in the editor |
| `piano-roll-width` | Number |  |  | Width of the piano roll sidebar in pixels |
| `hide-piano-roll` | Toggle |  |  | Hide the piano roll sidebar |
| `show-velocity-bars-on-notes` | Toggle |  |  | Show velocity bars on the notes in the piano roll |
| `show-note-names-on-notes` | Toggle |  |  | Show note names on the notes in the piano roll |
| `show-expression-menu-on-editor` | Toggle |  |  | Show the current-expression label and menu in the editor's top-right corner while the Expression tool is active. Defaults to on. |
| `mute-parameter-id` | Choice |  | plugin parameters | Parameter that controls this editor's muted state |
| `mute-parameter-index` | Number |  |  | Integer value of the mute parameter at which this editor is unmuted |
| `mute-parameter-enabled-value` | Choice |  | GUI properties | Value that enables or disables parameter-driven muting for this MIDI state |
| `continue-held-notes-value` | Choice |  | GUI properties | Value that controls whether held notes finish their duration when muted by parameter |
| `dice-mode-value` | Choice |  | GUI properties | Value that enables random expression dice mode for this MIDI state |
| `velocity-mode-value` | Choice |  | GUI properties | Value that controls velocity randomization: 0=Normal, 1=Dice Up, 2=Dice Down, 3=Dice Bi |
| `hide-playhead-if-zero` | Toggle |  |  | Hide the playhead when its position is zero |
| `expression-note-number-value` | Choice |  | GUI properties | Value that scopes the Expression tool's lollipops and paint brush to a single MIDI pitch - e.g. one drum lane. Value is a MIDI note number (0 to 127), or -1 to disable the filter (default). |
| `audition-while-editing-value` | Choice |  | GUI properties | Value that enables note audition while editing notes in the editor |
| `maximise-value` | Choice |  | GUI properties | Value (0/1) toggled by the maximise button in the editor's bottom-right corner. External listeners drive the layout response - resizing the container, rearranging panels, hiding the knobs panel. |

Colours: `text-colour`, `note-text-colour`, `background-colour`, `grid-white-note-colour`, `grid-black-note-colour`, `grid-white-note-highlighted-colour`, `grid-black-note-highlighted-colour`, `grid-line-colour-1`, `grid-line-colour-2`, `ruler-tick-colour`, `diff-line-colour`, `note-colour`, `note-outline-colour`, `lasso-colour`, `lasso-fill-colour`, `transform-rectangle-colour`, `transform-handles-colour`, `white-note-colour`, `black-note-colour`, `lasso-colour`, `lasso-fill-colour`, `lasso-fill-colour`, `white-note-highlighted-colour`, `black-note-highlighted-colour`, `hovered-note-colour`, `playhead-colour`, `playhead-hover-colour`, `loop-enabled-colour`, `loop-disabled-colour`, `loop-outline-colour`, `drag-and-drop-colour`, `hud-background-colour`, `hud-text-colour`, `expression-lollipop-colour`, `maximize-button-colour`

### MidiFileDropper

Drop target that imports MIDI files (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `midi-state-index` | Number |  |  | MIDI state index this dropper is connected to |
| `editor-bars-value` | Choice |  | GUI properties | Value that controls the number of bars in the editor |
| `convert-midi-files-value` | Choice |  | GUI properties | Value that triggers MIDI file conversion |
| `corner-radius` | Number |  |  | Corner radius of the drop zone in pixels |

Colours: `colour`

### SequencePresetMenu

Browse and load sequence presets (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `midi-state-index` | Number |  |  | MIDI state index this menu is connected to |
| `playhead-uid` | Choice |  | UIDs | UID of the playhead that drives this MIDI state |
| `editor-bars-value` | Choice |  | GUI properties | Value that controls the number of bars in the editor |
| `editor-key-value` | Choice |  | GUI properties | Value that controls the musical key of the editor |
| `editor-scale-value` | Choice |  | GUI properties | Value that controls the musical scale of the editor |
| `editor-snap-enabled-value` | Choice |  | GUI properties | Value that toggles snap-to-grid in the editor |
| `always-play-value` | Choice |  | GUI properties | Value bound to the Always Play menu item |
| `mouse-value` | Choice |  | GUI properties | Value updated with the mouse interaction state |
| `right-button-opens-menu` | Toggle |  |  | Right-click (and Ctrl-click) open the preset menu instead of loading the next preset |
| `drum-mode` | Toggle |  |  | Set to true if this is a drum sequence editor (hides transpose options) |
| `show-copy-paste` | Toggle |  |  | Show Copy/Paste Sequence items in the main menu |
| `show-capture` | Toggle |  |  | Show Capture / Capture (Merge) items in the main menu |
| `show-key-and-scale` | Toggle |  |  | Show Key and Scale submenus in the preset menu |
| `show-length` | Toggle |  |  | Show Length submenu in the preset menu |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### SequenceDragToExport

Drag a sequence out as a MIDI file (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `midi-state-index` | Number |  |  | MIDI state index to export from |
| `is-dragging-value` | Choice |  | GUI properties | Value set to 1 while a drag operation is active |

### SequenceRenderPanel

Render sequencer output to a clip (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `midi-state-index` | Number |  |  | MIDI state index to render from |
| `is-dragging-value` | Choice |  | GUI properties | Value set to 1 while a drag operation is active |
| `gui-state-value` | Choice |  | GUI properties | Value that controls the GUI render state |
| `hide-render-button` | Toggle |  |  | Hide the render button in the panel |
| `hide-export-area` | Toggle |  |  | Hide the export area in the panel |

### Transport

Transport state, tempo and position control (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `is-playing-value` | Choice |  | GUI properties | Value set to 1 when the host transport is playing |
| `tempo-value` | Choice |  | GUI properties | Value that receives the host tempo in BPM |
| `bars-value` | Choice |  | GUI properties | Value that receives the current bar position |
| `seconds-value` | Choice |  | GUI properties | Value that receives the current time in seconds |
| `start-bang-value` | Choice |  | GUI properties | Value that pulses when transport starts |
| `stop-bang-value` | Choice |  | GUI properties | Value that pulses when transport stops |
| `refresh-hz` | Number |  |  | Refresh rate for transport data updates in Hz |
| `start-trigger` | Choice |  |  | Trigger to fire when the host transport starts |
| `stop-trigger` | Choice |  |  | Trigger to fire when the host transport stops |

### NewMidiLearn

MIDI learn assignment surface (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `image` | Choice | 0 |  | Icon image displayed on the MIDI learn button |

Colours: `text`

### Playhead

Musical-time playhead driving sequenced values (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `playhead-uid` | Choice |  | UIDs | UID of this playhead |
| `parent-playhead-uid` | Choice |  | UIDs | UID of the parent playhead (empty = independent root) |
| `midi-state-index` | Number |  |  | Index of the MidiState this playhead drives (0-based) |
| `modifier-uid` | Choice |  | UIDs | UID of the Modifier to assign to this playhead |
| `score` | Text |  |  | Score string - pipe-separated slot content. Leave empty to let user own this. |
| `loop-mode-value` | Choice |  | GUI properties | Loop mode: 0=Once, 1=Loop, 2=PingPong - literal or dynamic |
| `trigger-scene-value` | Choice |  | GUI properties | Scene name or 1-based index to activate on rising edge |
| `trigger-row-value` | Choice |  | GUI properties | Row index (1-based) to activate on rising edge |
| `activate-value` | Choice |  | GUI properties | Crossing up activates playhead, crossing down deactivates |
| `host-sync-value` | Choice |  | GUI properties | 1 = follow host transport and position (speed still applies, restart triggers re-anchor), 0 = free-running - literal 0/1 or dynamic |
| `play-value` | Choice |  | GUI properties | Triggers play when value crosses above 0.5 |
| `play-from-start-value` | Choice |  | GUI properties | Rewinds then plays when value crosses above 0.5 |
| `toggle-play-value` | Choice |  | GUI properties | Crossing up starts, crossing down stops |
| `toggle-play-from-start-value` | Choice |  | GUI properties | Crossing up rewinds and plays, crossing down stops |
| `stop-value` | Choice |  | GUI properties | Triggers stop when value crosses above 0.5 |
| `rewind-value` | Choice |  | GUI properties | Triggers rewind when value crosses above 0.5 |
| `play-stop-value` | Choice |  | GUI properties | Toggles play/stop on rising edge |
| `loop-toggle-value` | Choice |  | GUI properties | Enables/disables looping - literal 0/1 or toggles on rising edge |
| `tempo-value` | Choice |  | GUI properties | Playhead tempo in BPM - literal number or dynamic value |
| `tempo-enabled-value` | Choice |  | GUI properties | Whether to use this playhead's own tempo (1) or inherit from parent (0). Absent = inferred from tempo-value presence. |
| `speed-value` | Choice |  | GUI properties | Tempo multiplier - 1.0=normal speed, 2.0=double speed, 0.5=half speed |
| `loop-start-bars-value` | Choice |  | GUI properties | Loop start position in bars - literal or dynamic |
| `loop-end-bars-value` | Choice |  | GUI properties | Loop end position in bars - literal or dynamic |
| `position-bars-value` | Choice |  | GUI properties | Jump to position in bars - literal or dynamic |

### Clip

MIDI clip player (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `clip-uid` | Choice |  | UIDs | UID of this clip |
| `modifier-uid` | Choice |  | UIDs | UID of the Modifier to assign to this clip |
| `transpose-value` | Choice |  | GUI properties | Transpose in semitones - literal integer or dynamic value |
| `velocity-scale-value` | Choice |  | GUI properties | Velocity scale multiplier - literal float or dynamic value |
| `gain-value` | Choice |  | GUI properties | Output gain multiplier - literal float or dynamic value |
| `muted-value` | Choice |  | GUI properties | Muted state - literal 0 or 1, or dynamic value |
| `length-qn-value` | Choice |  | GUI properties | Clip length in quarter notes - literal or dynamic |
| `num-bars-value` | Choice |  | GUI properties | Clip length in bars - literal integer or dynamic |

### Playlist

Ordered clip playlist player (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `playlist-uid` | Choice |  | UIDs | UID of this playlist |
| `modifier-uid` | Choice |  | UIDs | UID of the Modifier to assign to this playlist |
| `score` | Text |  |  | Score string - pipe-separated slot content. Leave empty to let user own this. |
| `loop-mode-value` | Choice |  | GUI properties | Loop mode: 0=Once, 1=Loop, 2=PingPong - literal or dynamic |
| `trigger-scene-value` | Choice |  | GUI properties | Scene name or 1-based index to activate on rising edge |
| `trigger-row-value` | Choice |  | GUI properties | Row index (1-based) to activate on rising edge |

### Modifier

Transform MIDI notes and values in the processing chain (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `modifier-uid` | Choice |  | UIDs | UID of this Modifier |
| `transpose-value` | Choice |  | GUI properties | Transpose in semitones - literal integer or dynamic value |
| `velocity-scale-value` | Choice |  | GUI properties | Velocity scale multiplier - literal float or dynamic value |
| `gain-value` | Choice |  | GUI properties | Output gain multiplier - literal float or dynamic value |
| `muted-value` | Choice |  | GUI properties | Muted state - literal 0 or 1, or dynamic value |
| `launch-mode-value` | Choice |  | GUI properties | Launch mode: 0=Gate, 1=Retrigger, 2=Stop, 3=Toggle - literal or dynamic |
| `launch-quantize-value` | Choice |  | GUI properties | Launch quantize: 0=None, 1=Beat, 2=Bar, 3=Eighth, 4=Sixteenth - literal or dynamic |

### MidiTrigger

Fire values and actions from incoming MIDI (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `miditrigger-uid` | Choice |  | UIDs | UID of this MidiTrigger. |
| `position` | Choice |  | GUI properties | Processing order within the trigger stage (0 = first). |
| `playhead-uid` | Choice |  | UIDs | The playhead this trigger controls. |
| `midi-channel-value` | Choice |  | GUI properties | MIDI channel. 0 = all channels. |
| `gate-enabled-value` | Choice |  | GUI properties | Notes in this range start and stop playback. |
| `gate-low-note-value` | Choice |  | GUI properties | Lowest note in the gate range. |
| `gate-high-note-value` | Choice |  | GUI properties | Highest note in the gate range. |
| `gate-legato-value` | Choice |  | GUI properties | Gate overlap behaviour. On (default) = first key plays, overlapping keys held; off = every press restarts. |
| `gate-overrides-parameter-select` | Choice |  | GUI properties | When on, gate notes block parameter changes from other notes. |
| `retrigger-enabled-value` | Choice |  | GUI properties | Notes in this range restart playback. |
| `retrigger-low-note-value` | Choice |  | GUI properties | Lowest note in the retrigger range. |
| `retrigger-high-note-value` | Choice |  | GUI properties | Highest note in the retrigger range. |
| `retrigger-legato-value` | Choice |  | GUI properties | Retrigger overlap behaviour. On = only first press restarts (overlapping presses ignored); off (default) = every press restarts. |
| `stop-enabled-value` | Choice |  | GUI properties | Notes in this range stop playback. |
| `stop-low-note-value` | Choice |  | GUI properties | Lowest note in the stop range. |
| `stop-high-note-value` | Choice |  | GUI properties | Highest note in the stop range. |
| `transpose-enabled-value` | Choice |  | GUI properties | Notes in this range shift the pitch of playback. |
| `transpose-low-note-value` | Choice |  | GUI properties | Lowest note in the transpose range. |
| `transpose-high-note-value` | Choice |  | GUI properties | Highest note in the transpose range. |
| `transpose-root-note-value` | Choice |  | GUI properties | Note that produces no pitch shift. Default is C3. |
| `transpose-mode-value` | Choice |  | GUI properties | 0 = chromatic (semitones), 1 = diatonic (scale steps). |
| `select-enabled-value` | Choice |  | GUI properties | Notes in this range select a parameter, snapshot, or value. |
| `select-type-value` | Choice |  | GUI properties | What to set. 0 = parameter, 1 = snapshot, 2 = value, 3 = sequence step |
| `select-low-note-value` | Choice |  | GUI properties | Lowest note in the select range. |
| `select-high-note-value` | Choice |  | GUI properties | Highest note in the select range. |
| `select-start-value` | Choice |  | GUI properties | Value sent for the lowest note or CC 0. |
| `select-max-value` | Choice |  | GUI properties | Value sent for the highest note or CC 127. |
| `select-parameter` | Choice |  | plugin parameters | Parameter to control when type is Parameter. |
| `select-value-id` | Choice |  | GUI properties | Value to control when type is Value. |
| `select-toggle-mode` | Choice |  | GUI properties | 0 = off, 1 = toggle between start and max value on each press, 2 = pulse max then start after 20ms, 3 = pulse fast, max then start immediately (Value type only). |
| `select-note-priority-value` | Choice |  | GUI properties | Which held key wins when keys overlap. Releasing the winner returns to the next held key. 0 = off, 1 = last (default), 2 = lowest, 3 = highest. |
| `cc-to-select-enable-value` | Choice |  | GUI properties | Use a MIDI CC to drive the select range. |
| `cc-to-select-cc-number-value` | Choice |  | GUI properties | MIDI CC number (0 to 127). |
| `cc-to-select-trigger-mode-value` | Choice |  | GUI properties | Fire the trigger-trigger on certain CC edges. 0 = off, 1 = on change, 2 = >0, 3 = >63, 4 = max, 5 = strum. |
| `trigger-enabled-value` | Choice |  | GUI properties | Notes in this range fire a named action. |
| `trigger-low-note-value` | Choice |  | GUI properties | Lowest note in the trigger range. |
| `trigger-high-note-value` | Choice |  | GUI properties | Highest note in the trigger range. |
| `trigger-trigger` | Choice |  |  | Action to fire (e.g. 'Randomize Preset'). |
| `consume-mode-value` | Choice |  | GUI properties | How notes pass through. 0 = pass all, 1 = block trigger notes, 2 = block all. |
| `scale-constrain-mode-value` | Choice |  | GUI properties | Snap notes to the current scale. 0 = off, 1 = always, 2 = only when transposed. |
| `quantise-value` | Choice |  | GUI properties | Delay triggers until the next beat. 0 = off, 1 = 1/16, 2 = 1/8, 3 = 1/4, 4 = bar. |
| `trigger-colour` | Text |  |  | Colour for keys in this trigger's ranges. |
| `trigger-label` | Text |  |  | Optional label drawn on the keyboard. |
| `tooltip` | Text |  |  | Tooltip shown when hovering keys in this trigger's ranges. |

### LFO

Processor-side LFO with MIDI and value outputs (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `lfo-uid` | Choice |  | UIDs | UID of this LFO |
| `input-buffer-uid` | Choice |  | UIDs | Read MIDI from this named cable instead of the main stream. Empty = main. The producer writing this cable must sit at a lower position than this object. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `consume-mode` | Choice |  | GUI properties | How input notes are passed through: 0 (default) = pass all input notes, 1 = block trigger notes (in-range blocked, out-of-range passed), 2 = block all input notes. Range = [input-low-note, input-high-note] with the input-channel filter (unset = midi-channel). Off-pairing follows on-pairing: a held note's release passes iff its press passed. |
| `waveform` | Choice | pWaveformOptions[0] | Sine, Triangle, Square, Saw Up, Saw Down, Sample And Hold, Random Walk | LFO waveform (literal or property). Literal names: sine, triangle, square, saw up, saw down, sample and hold, random walk. A property reference must hold a 0..6 index (0=sine, 1=triangle, 2=square, 3=saw up, 4=saw down, 5=sample and hold, 6=random walk). |
| `pulse-width` | Choice |  | GUI properties | Pulse width 0..1 - affects triangle and square; 0.5 = symmetric |
| `refresh-hz` | Number |  |  | Refresh rate in Hz (static, default 60) |
| `stop-with-host` | Toggle |  |  | Pause output and reset phase on transport stop |
| `sync-to-host` | Choice |  | GUI properties | Sync LFO to host transport (frequency becomes cycles per bar) |
| `frequency` | Choice |  | GUI properties | LFO frequency in Hz (literal or property) |
| `min-value` | Choice |  | GUI properties | Minimum output value |
| `max-value` | Choice |  | GUI properties | Maximum output value |
| `phase-offset` | Choice |  | GUI properties | Phase offset 0..1 |
| `enabled` | Choice |  | GUI properties | Property that gates the LFO on/off |
| `reset-value` | Choice |  | GUI properties | Property whose rising edge resets phase |
| `trigger-mode` | Choice |  | GUI properties | 0 = off (no scan, legacy behaviour), 1 = reset (phase resets), 2 = fade-in (amplitude ramps 0->1 over fade-time), 3 = attack (amplitude ramps 1->0 over fade-time, LFO active for the fade duration), 4 = gate (LFO active only while notes held), 5 = gate-free (gate without phase reset, phase-continuous). Modes 1-4 trigger on the rising edge of held-note count (0 -> >0) by default; set legato to 0 to retrigger on every fresh note-on. Channel filter = input-channel (unset = midi-channel). |
| `fade-time` | Choice |  | GUI properties | Fade time in seconds for modes 2 (fade-in) and 3 (attack). Default 0.5. |
| `input-channel` | Choice |  | GUI properties | Trigger input-channel filter. Empty (default) = defer to midi-channel (void midi-channel = 1, so legacy patches keep triggering on ch1); 0 = all channels; 1-16 = that channel. Also filters the use-input-note-number held set and the poly AT fan-out, which share the trigger scan. Literal or property. |
| `input-low-note` | Choice |  | GUI properties | Trigger-range low note (0-127). Notes outside the range are ignored for trigger purposes. Default 0. |
| `input-high-note` | Choice |  | GUI properties | Trigger-range high note (0-127). Default 127. |
| `range-repeat` | Choice |  | GUI properties | 0/empty = off: [input-low-note, input-high-note] is a single contiguous trigger window. N > 0 repeats that window every N semitones, anchored on the low note, so the same pitch-class span triggers in every register (12 = octaves, 7 = fifths, 1 = every note); width is capped to one period. Because use-input-note-number shares this set, it also shapes which held notes feed the note modes. With repeat on, the octave of low/high stops mattering - only their pitch classes and span do. Literal or property. |
| `legato` | Choice |  | GUI properties | 1/empty (default) = legato: only the first note of a phrase (empty -> held edge) retriggers the phase/envelope; overlapping notes don't. 0 = every fresh note-on retriggers (phase reset for modes 1-4, envelope re-arm for modes 2-5). Per-note poly-aftertouch sweeps are unaffected either way: on a mid-hold retrigger the per-note stamps are rebased so held notes stay continuous. Literal or property. |
| `output-value` | Choice |  | GUI properties | Property to write the LFO output to |
| `normalised-output` | Choice |  | GUI properties | Property to write the normalised 0..1 LFO output to (envelope-scaled, before min/max range is applied) |
| `phasor-output` | Choice |  | GUI properties | Property to write the LFO phasor to: the 0..1 effective phase driving the waveform (phase-offset applied) |
| `parameter` | Choice |  | plugin parameters | Parameter to modulate |
| `cc-number` | Choice |  | GUI properties | MIDI CC number 0-127 (empty = off) |
| `polyphonic-aftertouch-channel` | Choice |  | GUI properties | Emit the LFO output as polyphonic aftertouch on this MIDI channel 1-16 (literal or property; empty/0 = off). Independent of midi-channel. Note source: note-number-min, or every held input note when use-input-note-number is on (same held set, channel filter and note range as the trigger scan) - one shared value fanned to all held notes. No reset is emitted on disable/delete; the per-note default fan-out re-stamps future note-ons. To process or address sequencer notes, set process-band to after_sequencers. |
| `pitchbend-enable` | Choice |  | GUI properties | Emit MIDI pitchbend (0/1) |
| `note-mode` | Choice |  | GUI properties | Note mode: 0=off, 1=gate, 2=steps, 3=up, 4=down, 5=up-down, 6=contour, 7=euclidean (steps=note-count, onsets=min, vel=max) |
| `use-input-note-number` | Choice |  | GUI properties | When on (1), note modes source pitch from currently-held input notes in [input-low-note, input-high-note] on the input channel (input-channel; unset = midi-channel), ignoring [note-number-min, note-number-max]. Modes 1 (gate) and 2 (steps) use the most recently pressed held note; modes 3/4/5 walk the held set in pitch order (cycling if held-count < note-count); modes 6 (contour) and 7 (euclidean) quantize the waveform contour into the held set. Silent when no notes are held. 0 = off (default). |
| `use-input-note-velocity` | Choice |  | GUI properties | When on (1), note velocity is sourced from the input notes: per held note when use-input-note-number is on (each note of a walked set carries its own velocity), otherwise the last in-range note-on (kept through release). 127 until the first input note arrives. When off (default), velocity uses max-value for modes 1/6/7 (127 if unset) or the LFO output for the other modes (127 when neither min-value nor max-value is authored). Same range/channel filter as the trigger scan. Literal or property. |
| `note-number-min` | Choice |  | GUI properties | MIDI note number (0-127) |
| `note-number-max` | Choice |  | GUI properties | MIDI note number max (reserved for arpeggio modes) |
| `note-count` | Choice |  | GUI properties | Note pairs per LFO cycle in mode 2 (0 = no notes) |
| `midi-channel` | Choice |  | GUI properties | MIDI channel 1-16 (void = 1). Tags LFO note/CC/PB output; also filters trigger-mode input notes only when input-channel is unset. |

### Envelope

Processor-side envelope with MIDI and value outputs (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `envelope-uid` | Choice |  | UIDs | UID of this envelope |
| `input-buffer-uid` | Choice |  | UIDs | Read MIDI from this named cable instead of the main stream. Empty = main. The producer writing this cable must sit at a lower position than this object. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `consume-mode` | Choice |  | GUI properties | How input notes are passed through: 0 (default) = pass all input notes, 1 = block gate notes (in-range blocked, out-of-range passed), 2 = block all input notes. Range = [input-low-note, input-high-note] with the input-channel filter (unset = midi-channel). Off-pairing follows on-pairing: a held note's release passes iff its press passed. |
| `refresh-hz` | Number |  |  | Refresh rate in Hz (static, default 60) |
| `stop-with-host` | Toggle |  |  | Snap envelope to Idle on transport stop |
| `attack` | Choice |  | GUI properties | Attack time in seconds (default 0.01). 0 = instant. |
| `decay` | Choice |  | GUI properties | Decay time in seconds (default 0.1). Time to fall from peak to sustain (or to 0 in one-shot). |
| `sustain` | Choice |  | GUI properties | Sustain level, 0..1 normalized (default 0.7). Ignored in one-shot mode. |
| `release` | Choice |  | GUI properties | Release time in seconds (default 0.3). Time to fall from current envelope to 0 after gate-off. Ignored in one-shot mode. |
| `curve` | Choice |  | GUI properties | 0 = linear ramps, 1 = exponential (analog-style, fast start / asymptotic to target). Applied uniformly to attack, decay and release. |
| `one-shot` | Choice |  | GUI properties | 0 = ADSR (gate-off triggers Release). 1 = AD (gate-off ignored; envelope runs Attack -> Decay(target=0) -> Idle from a single trigger). Default 0. |
| `retrigger-mode` | Choice |  | GUI properties | Behaviour when a new gate-on arrives while not Idle. 0 = from-current (analog smooth, no click). 1 = from-zero (envelope reset to 0, then Attack). 2 = ignore-while-busy (only Idle responds). Default 0. |
| `enabled` | Choice |  | GUI properties | Hard enable. When 0, envelope is forced to Idle and output is held at min-value. |
| `reset-value` | Choice |  | GUI properties | Property whose rising edge forces envelope to Idle (kill any tail). Useful for panic/stop wiring. |
| `gate-value` | Choice |  | GUI properties | Property-edge gate source. Rising edge (>0.5) triggers Attack; falling edge triggers Release. OR'd with the MIDI gate. Leave empty to disable the property gate. |
| `input-channel` | Choice |  | GUI properties | MIDI gate input-channel filter. Empty (default) = defer to midi-channel (void midi-channel = 1, so legacy patches keep gating on ch1); 0 = all channels; 1-16 = that channel. Literal or property. |
| `input-low-note` | Choice |  | GUI properties | MIDI gate range low note (0-127). Default 0. Set low > high to disable the MIDI gate. |
| `input-high-note` | Choice |  | GUI properties | MIDI gate range high note (0-127). Default 127. |
| `range-repeat` | Choice |  | GUI properties | 0/empty = off: the gate is the single contiguous window [input-low-note, input-high-note]. N > 0 repeats that window every N semitones, anchored on the low note, so the same pitch-class span gates in every register (12 = octaves, 7 = fifths, 1 = every note); width is capped to one period. With repeat on, the octave of low/high stops mattering - only their pitch classes and span do. Literal or property. |
| `legato` | Choice |  | GUI properties | 0/empty (default) = every fresh note-on retriggers the global envelope, through retrigger-mode (so mode 2 ignore-while-busy still ignores). 1 = legato: only the opening edge of the combined gate (first note / property-gate rise) triggers Attack; additional notes played while the gate is open don't retrigger. Applies in one-shot mode too. Per-note poly-aftertouch envelopes are unaffected either way - each note already runs its own machine. The property gate stays edge-based. Literal or property. |
| `min-value` | Choice |  | GUI properties | Output value when envelope = 0 (Idle / released state) |
| `max-value` | Choice |  | GUI properties | Output value when envelope = 1 (peak of Attack) |
| `output-value` | Choice |  | GUI properties | Property to write the envelope output to (timer-rate, throttled) |
| `parameter` | Choice |  | plugin parameters | Parameter to modulate (output clamped to 0..1) |
| `cc-number` | Choice |  | GUI properties | MIDI CC number 0-127 (empty = off) |
| `polyphonic-aftertouch-channel` | Choice |  | GUI properties | Emit the envelope as polyphonic aftertouch on this MIDI channel 1-16 (literal or property; empty/0 = off). Independent of midi-channel. Each gate note runs its own envelope: its note-on triggers Attack (per retrigger-mode), its note-off triggers Release, and the note keeps receiving AT through its release tail until its own envelope reaches Idle. The property gate drives only the global (CC/PB/parameter) envelope. No reset is emitted on delete. To address sequencer notes, set process-band to after_sequencers. |
| `pitchbend-enable` | Choice |  | GUI properties | Emit MIDI pitchbend (0/1). Output is treated as the raw 14-bit PB value (0..16383). |
| `midi-channel` | Choice |  | GUI properties | MIDI channel 1-16 (void = 1). Tags envelope CC/PB output; also filters MIDI gate input notes only when input-channel is unset. |

### Generator

Map an input value to notes, CC, pitchbend or a parameter (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `generator-uid` | Choice |  | UIDs | UID of this Generator |
| `input-buffer-uid` | Choice |  | UIDs | Optional: merge the generated output into this named cable's stream. Empty with an output cable set = pure source (only generated events reach the output cable). Empty with no output cable = generate into the main stream. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `enabled` | Choice |  | GUI properties | Master bypass (0 = off, 1 = on; default 1). When off, any held generated note is released (no stuck notes) and output generation stops; CC/PB/parameter values freeze and resume on re-enable. Literal or property. |
| `input-value` | Choice |  | GUI properties | Input value that drives the output (the 'phase' signal) |
| `input-min-value` | Choice |  | GUI properties | Bottom of input range (default 0) |
| `input-max-value` | Choice |  | GUI properties | Top of input range (default 1) |
| `smooth-mode` | Choice |  | GUI properties | Input smoothing: 0 = off, 1 = linear (smooth-ms = full 0..1 traversal time), 2 = exponential (smooth-ms = time constant, 63% convergence). Applied to the normalised input, so note logic, CC/PB and parameter all follow the smoothed signal. Literal or property. |
| `smooth-ms` | Choice |  | GUI properties | Base smoothing time in milliseconds (0/empty = off). smooth-up-ms and smooth-down-ms add onto this per direction. Literal or property. |
| `smooth-up-ms` | Choice |  | GUI properties | Added to smooth-ms while the input is rising. Negative allowed; the effective rise time is floored at 0 (= instant rise). Empty = 0. Literal or property. |
| `smooth-down-ms` | Choice |  | GUI properties | Added to smooth-ms while the input is falling. Negative allowed; the effective fall time is floored at 0 (= instant fall). Empty = 0. Literal or property. |
| `min-value` | Choice |  | GUI properties | Output minimum (also k=onsets for euclidean mode 7) |
| `max-value` | Choice |  | GUI properties | Output maximum (also velocity source for gate/contour/euclidean modes) |
| `parameter` | Choice |  | plugin parameters | Parameter to modulate |
| `cc-number` | Choice |  | GUI properties | MIDI CC number 0-127 (empty = off) |
| `polyphonic-aftertouch-channel` | Choice |  | GUI properties | Emit the mapped output as polyphonic aftertouch on this MIDI channel 1-16 (literal or property; empty/0 = off). Independent of midi-channel. The note is the fixed note-number-min (the Generator has no input-note scan; use the LFO's poly AT output for per-held-note fanning). No reset is emitted on bypass/delete; the per-note default fan-out re-stamps future note-ons. To address sequencer notes, set process-band to after_sequencers. |
| `pitchbend-enable` | Choice |  | GUI properties | Emit MIDI pitchbend (0/1) |
| `note-mode` | Choice |  | GUI properties | Note mode: 0=off, 1=gate, 2=steps, 3=up, 4=down, 5=up-down, 6=contour, 7=euclidean (n=note-count, k=min-value, vel=max-value) |
| `notes-off-at-minimum` | Choice |  | GUI properties | 0 = off (default), 1 = no note is emitted while the input sits at or below input-min-value, and any held note is released. Every note mode's first step is an on-window, so without this a controller resting at zero sounds a note continuously. Compared against the raw input, so smoothing does not delay the release. Literal or property. |
| `note-number-min` | Choice |  | GUI properties | MIDI note number (0-127) |
| `note-number-max` | Choice |  | GUI properties | MIDI note number max (top of pitch range for arpeggio/contour modes) |
| `note-count` | Choice |  | GUI properties | Note pairs per cycle (or step count n for euclidean mode 7) |
| `key` | Choice |  | GUI properties | Scale root pitch class (0 = C ... 11 = B) |
| `scale` | Choice |  | GUI properties | Scale (0 = None, 1 = Major ... 7 = Freygish). Up/Down/Up-Down step by scale degree. |
| `midi-channel` | Choice |  | GUI properties | MIDI channel 1-16 |

### Calculator

Maths and MIDI transformer over processor-side values (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `calculator-uid` | Choice |  | UIDs | UID of this Calculator |
| `expression` | Text |  |  | Math expression to evaluate (use a, b, c, d as input variables) |
| `input-a-value` | Choice |  | GUI properties | Value to read as input variable 'a' |
| `input-b-value` | Choice |  | GUI properties | Value to read as input variable 'b' |
| `input-c-value` | Choice |  | GUI properties | Value to read as input variable 'c' |
| `input-d-value` | Choice |  | GUI properties | Value to read as input variable 'd' |
| `output-value-1` | Choice |  | GUI properties | Value to write the first output result to |
| `bang-value-1` | Choice |  | GUI properties | Value pulsed to 1 then reset to 0 when the first output updates |
| `output-value-2` | Choice |  | GUI properties | Value to write the second output result to |
| `bang-value-2` | Choice |  | GUI properties | Value pulsed to 1 then reset to 0 when the second output updates |
| `output-value-inverted` | Choice |  | GUI properties | Value to write the inverted output result to |
| `input-a-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'a' |
| `input-b-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'b' |
| `input-c-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'c' |
| `input-d-parameter` | Choice |  | plugin parameters | Parameter to read as input variable 'd' |
| `output-parameter` | Choice |  | plugin parameters | Parameter to write the output result to |
| `enabled` | Choice |  | GUI properties | Value that enables or disables evaluation. In MIDI mode, 0 bypasses the transformer (held notes released, stream passes through). |
| `dont-init` | Toggle |  |  | Skip evaluating the expression on initialization |
| `only-input-a-hot` | Toggle |  |  | Only input A triggers evaluation; changes to B, C, D are ignored |
| `input-a-bangs` | Toggle |  |  | Input A only triggers on a rising edge (0 to positive transition) |
| `enable-midi` | Toggle |  |  | Run as an audio-thread MIDI transformer. When on, the message-thread evaluation path no longer drives output-parameter and the object consumes the stream, evaluating the expression per matching event. output-value and bang are published by the 400 Hz monitor: events arriving within one tick coalesce into a single update and a single bang, so a chord gives one bang, not one per note. Symbols: note, vel, channel (data byte 1/2 + channel of the event). Dynamic inputs must come through a-d (snapshotted); bare property symbols resolve to 0 here. |
| `input-buffer-uid` | Choice |  | UIDs | Read MIDI from this named cable instead of the main stream. Empty = main. The producer writing this cable must sit at a lower position than this object. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `midi-filter` | Text |  |  | Comma-delimited event types to transform: note, cc, pitchbend, aftertouch (channel pressure; alias channel-pressure), polyphonic-aftertouch (per-note PAT). Empty = note. Generic symbols note/vel are data byte 1/2 per type (CC: controller/value; pitchbend: vel = 0..16383; aftertouch: vel = pressure; polyphonic-aftertouch: note = key, vel = pressure). |
| `destination` | Choice |  | GUI properties | Event field the expression result writes back into: note, vel, channel. dont_output drops any event. Notes only: result vel<=0, note<0, or channel<1 also drops (a dropped note-on drops its matching note-off). |
| `input-channel` | Choice |  | GUI properties | MIDI input-channel filter (-1 = match nothing, 0 = any, 1-16). Literal or property. Non-matching events pass through untouched, so -1 makes the transformer inert without disturbing the stream. |
| `input-low-note` | Choice |  | GUI properties | Note-range low (0-127; notes and polyphonic aftertouch). Literal or property. Out-of-range events pass untransformed. |
| `input-high-note` | Choice |  | GUI properties | Note-range high (0-127; notes and polyphonic aftertouch). Literal or property. |
| `consume-mode` | Choice |  | GUI properties | Literal or property. What happens to input events the transformer sees: 0 = merge (emit the original note alongside the transformed copy); 1 = block in-range (default - in-range originals are consumed and replaced by the transformed output, out-of-range notes pass through); 2 = block all (as 1, but out-of-range notes are also dropped, so only the transformed note output survives); 3 = tap (all filtered types: everything passes through unmodified, the expression only drives the output values - dont_output suppresses the update). Modes 0-2 affect notes only (no effect on cc/pitchbend/aftertouch). |

### Mapper

Chord, arp and loop engine mapping input notes (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `mapper-uid` | Choice |  | UIDs | UID of this Mapper |
| `input-buffer-uid` | Choice |  | UIDs | Read MIDI from this named cable instead of the main stream. Empty = main. The producer writing this cable must sit at a lower position than this object. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `enabled` | Choice |  | GUI properties | Master bypass (0 = off, 1 = on; default 1) |
| `consume-mode` | Choice |  | GUI properties | MidiTrigger-style: 0 = pass all input notes, 1 = block trigger notes (in-range blocked, out-of-range passed), 2 = block all input notes. The transformed copy is always emitted for in-range notes. |
| `input-channel` | Choice |  | GUI properties | MIDI input-channel filter (0 = all channels, 1-16 = filter to that channel) |
| `output-channel` | Choice |  | GUI properties | Transformed-note output channel (0 = keep the input note's channel, 1-16 = re-tag transformed notes to that channel). The dry input passthrough keeps its source channel. |
| `input-low-note` | Choice |  | GUI properties | Trigger-range low note (0-127). Notes below are not transformed; they pass or block per consume-mode. |
| `input-high-note` | Choice |  | GUI properties | Trigger-range high note (0-127). Notes above are not transformed; they pass or block per consume-mode. |
| `range-repeat` | Choice |  | GUI properties | 0/empty = off: [input-low-note, input-high-note] is a single contiguous transform window. N > 0 repeats that window every N semitones, anchored on the low note, so the same pitch-class span is transformed in every register (12 = octaves, 7 = fifths, 1 = every note); width is capped to one period. Note: chord-bank-mode=1 slot selection still uses the raw contiguous range and ignores repeat. Literal or property. |
| `transpose-semitones` | Choice |  | GUI properties | Transpose offset in semitones, applied to the transformed copy |
| `note-velocity` | Choice |  | GUI properties | Fixed velocity for the generated (echo/chord/arp/loop) notes: 0 = keep the played velocity (and strum accents); 1-127 = force every generated note to that velocity, overriding accents. The dry input passthrough keeps its own velocity. Literal or property. |
| `note-probability` | Choice |  | GUI properties | Probability that each generated (echo/chord/arp/loop) note sounds (0-1): 0 = silent, 0.5 = ~50% chance per note, 1 = all play (default). Each output note rolls independently, so a multi-note chord/arp thins to a random subset every trigger; chord-loop re-rolls every repetition. The dry input passthrough is unaffected. Literal or property. |
| `snap-to-scale` | Choice |  | GUI properties | Snap to key/scale (0 = off, 1 = on). Gates the transformed pitch and mode 1's snapped original. |
| `snap-input-to-scale` | Choice |  | GUI properties | 0 = off, 1 = the passed-through input note (consume-mode 0, in range) is emitted snapped to key/scale instead of raw - never both copies. Requires scale > 0. |
| `key` | Choice |  | GUI properties | Scale root pitch class (0 = C, 1 = C#, ..., 11 = B) |
| `scale` | Choice |  | GUI properties | Scale (0 = None, 1 = Major, 2 = Minor, 3 = MajorPenta, 4 = MinorPenta, 5 = HarmonicMinor, 6 = Phrygian, 7 = Freygish) |
| `sync-to-host` | Choice |  | GUI properties | Delay unit (0 = seconds, 1 = bars synced to host) |
| `delay` | Choice |  | GUI properties | Delay time (seconds, or bars when sync-to-host is on). 0 = fire inline, no queue. In Strum mode this is the total strum length; in Arp mode the per-note interval. The input note fires at t=0 in Strum/Arp; when the input is consumed (consume-mode > 0) and use-input-in-chord = 0, the first generated note reclaims t=0 (strums re-spread so the last note still lands on delay; Straight mode is exempt). |
| `chord` | Choice |  | GUI properties | Comma-delimited semitone offsets from the input note, e.g. 4,7. The generated output REPLACES the single mapped note - include 0 to keep the input pitch in the generated chord. The input note itself is governed only by consume-mode. The pipe character \| separates chord slots into a bank (e.g. 3,7\|4,7) selected by select-chord. Max 128 offsets per slot, 128 slots; empty = single mapped note. Non-numeric strings bind as a property name for live chord swapping. |
| `chord-mode` | Choice |  | GUI properties | 0 = Off, 1 = Straight (all generated notes ride the delay together), 2 = Strum (last note lands on delay), 3 = Strum Accent First (vel 127 to 1), 4 = Strum Accent Last (vel 1 to 127), 5 = Strum Octave (pattern repeats +1 octave, captured input strike between octaves), 6 = Strum 2 Octaves, 7 = Strum 3 Octaves, 8 = Arp (monophonic - notes separated by delay, each step ends just before the next), 9 = Arp Octave (arp pattern repeats +1 octave, captured input strike between octaves), 10 = Arp 2 Octaves, 11 = Arp 3 Octaves, 12 = Shuffle Play (one random chord tone per trigger), 13 = Shuffle Play No Repeats (one random chord tone, never the same as the previous trigger) |
| `chord-loop` | Choice |  | GUI properties | 0 = off (default), 1 = the gesture loops while the key is held, one cycle per delay interval on the loop grid (keeps playing through transport stop; quantize-trigger snaps the cycle start when the grid is live). The selected chord-mode shapes each cycle: Straight = a repeating block chord; Strum modes = the strum replayed with its own timing each division (last note lands on every division boundary, notes overlap with per-note gates); Arp modes = the pattern as monophonic steps, one per division; Shuffle Play = a fresh random chord tone every division (No Repeats honoured per division); chord-mode Off or an empty chord = a note repeat. Rests are honoured as silent steps; note-probability re-rolls every repetition; gate-length, swing and restart-on-change apply. Release ends the loop. Literal or property. |
| `direction` | Choice |  | GUI properties | Read direction through the chord list (not pitch): Down = left-to-right, Up = right-to-left. Up, Down Up and Up Down add a captured strike at the input pitch (Up/Down Up resolve on it; Up Down passes through it mid-gesture). 0 = Down, 1 = Up, 2 = Down Up, 3 = Up Down, 4 = Down Faster (intervals shrink), 5 = Down Slower (intervals grow), 6 = Random Order, 7 = Random (order + timing in [0, delay]) |
| `select-chord` | Choice |  | GUI properties | 0-based index of the active chord slot when the chord contains the pipe character \| slots. Clamped to the available slots. Bind to a property for snapshot/trigger-driven chord changes. |
| `chord-bank-mode` | Choice |  | GUI properties | 0 (default) = chord offsets are relative to the input note. 1 = chord strings are ABSOLUTE MIDI notes (e.g. 60,64,67 is C major at middle C) and the input note selects the chord slot: slot = (note minus input-low-note) plus select-chord, clamped to the bank. select-chord acts as a bank-page offset; with a single-note key range it is the sole selector. |
| `use-input-in-chord` | Choice |  | GUI properties | 0 (default) = chord notes only. 1 = gestures include captured input-pitch strikes (Up resolve, octave boundaries, bounce pivots) - useful when the input note isn't musically relevant to the bank material. |
| `inversion` | Choice |  | GUI properties | 0 = Off, 1 = 1st +8va, 2 = 2nd +8va, 3 = 1st+2nd +8va, 4 = 1st -8va, 5 = 2nd -8va, 6 = 1st+2nd -8va, 7 = captured input-pitch strikes +8va, 8 = captured -8va (Up / Down Up / Up Down only), 9 = Spread (open voicing), 10 = Random per trigger |
| `delay-input-for-settle` | Choice |  | GUI properties | 0 = off, 1 = on (default). Defers in-range input notes by ~one buffer + 5ms so message-thread parameter changes (chord, chord-mode, direction, select-chord, transpose, delay, ...) driven from same-sample MidiTriggers have time to settle before the Mapper builds the chord plan. Stale snapshots on the first note of a gesture produce the wrong chord, direction or rhythm for the entire gesture, so this is on by default. Disable for tightest input response if you aren't automating Mapper parameters alongside input notes. |
| `quantize-trigger` | Choice |  | GUI properties | 0 = off (default), 1 = on. One-shot Arp and chord-loop only. Snaps the gesture to the host grid (division = the delay/pulse): play in the half-division AFTER a boundary and the first note fires immediately; play in the half-division BEFORE the boundary and it waits for the boundary - the next note then lands on the next boundary. No effect when sync-to-host is off or the transport is stopped. Literal or property. |
| `gate-length` | Choice |  | GUI properties | Arp / chord-loop note length as a fraction of the division (0.01-1). Empty/void = the default detached feel (the note ends a hair before the next step). Literal or property. |
| `swing` | Choice |  | GUI properties | Swing (Arp / chord-loop only): Arp and chord-loop step modes delay every other grid step (off-beats); chord-loop strum cycles delay alternate WHOLE cycles. 0 = straight, 1 = max (halfway to the next step/division), ~0.67 = triplet feel. No effect on one-shot Strum, Straight or Random. |
| `restart-on-change` | Choice |  | GUI properties | 0 = off (default), 1 = on. chord-loop only. When a sequence parameter changes (chord, chord-mode, direction, inversion, select-chord, delay, ...) while keys are held: 0 = each loop continues from its current step; 1 = every held loop restarts from step 0 at the next division. Literal or property. |
| `pat-follow` | Choice |  | GUI properties | 1 = on (default): PAT follows the note mapping - an event on a source key is replicated onto every mapping this Mapper has active for that key (the passed original, every transformed/chord/loop note), each replica scheduled at its mapping's plan time so delayed/strummed notes get their expression time-shifted with them. Replicas keep the PAT's own channel; the raw event is consumed. With nothing active for the key it gates like a note: consume-mode 0 passes, 1 passes out-of-range only, 2 blocks. 0 = raw passthrough. Literal or property. |

### Arpeggiator

Pattern arpeggiator over held notes (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `arp-uid` | Choice |  | UIDs | UID of this Arpeggiator |
| `input-buffer-uid` | Choice |  | UIDs | Read MIDI from this named cable instead of the main stream. Empty = main. The producer writing this cable must sit at a lower position than this object. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `enabled` | Choice |  | GUI properties | Master bypass (0 = off, 1 = on; default 1). Disabling flushes sounding notes and passes input through; the held set keeps tracking so re-enabling mid-hold is clean. |
| `consume-mode` | Choice |  | GUI properties | How input notes are passed through: 0 = pass all input notes, 1 = block trigger notes (in-range blocked, out-of-range passed), 2 = block all input notes. |
| `midi-channel` | Choice |  | GUI properties | MIDI channel filter (0 = any, 1-16 = specific). Non-matching notes pass through untouched. |
| `input-low-note` | Choice |  | GUI properties | Hard-filter low note (0-127). Notes below pass through untouched. |
| `input-high-note` | Choice |  | GUI properties | Hard-filter high note (0-127). Notes above pass through untouched. |
| `sync-to-host` | Choice |  | GUI properties | Rate unit (0 = seconds, 1 = bars synced to host tempo). Same semantics as Mapper's delay. |
| `rate` | Choice |  | GUI properties | Step length (seconds, or bars when sync-to-host is on; default 0.25). With sync on, 0.25 = a 1/4 bar pulse, 0.0625 = 1/16. Tempo changes track live. |
| `direction` | Choice |  | GUI properties | 0 = Up, 1 = Down, 2 = Up Down, 3 = Down Up, 4 = As Played, 5 = Random, 6 = Random Walk, 7 = Chord (all notes every step). Ignored when the pattern is a note-order preset (9-14). |
| `octaves` | Choice |  | GUI properties | Octave range 1-4 (default 1) |
| `octave-mode` | Choice |  | GUI properties | 0 = Pool (chord duplicated across octaves, direction walks the whole pool - classic analog), 1 = Per-Octave (full direction cycle plays, then repeats shifted +12 per octave) |
| `pattern` | Choice |  | GUI properties | 0 = Straight, 1 = Accent First, 2 = Offbeat Accent, 3 = Build, 4 = Fade, 5 = Rest 4th (x x x .), 6 = Syncopated, 7 = Offbeats (. x . x), 8 = Sparse, 9 = Stutter (each note x2), 10 = Pedal Low, 11 = Pedal High, 12 = Converge, 13 = Diverge, 14 = Zigzag, 15 = Build & Rest. Patterns 0-8 and 15 are rhythm/velocity masks (rests don't advance the note cursor); 9-14 are note-order presets that override direction. |
| `hold-mode` | Choice |  | GUI properties | 0 = Off, 1 = Latch (chord keeps playing after release; a fresh chord after full release replaces it), 2 = Toggle (re-pressing a held note removes it; note-offs ignored) |
| `gate-length` | Choice |  | GUI properties | Note length as a fraction of a step, 0.01-2.0 (default 0.5). Values > 1 overlap into following steps (legato); same-pitch overlaps are resolved off-before-on, no stuck notes. |
| `velocity-mode` | Choice |  | GUI properties | 0 = Pattern (each pattern step carries its own velocity), 1 = As Played (the held note's velocity), 2 = Fixed at 100 |
| `swing` | Choice |  | GUI properties | 0-1 (default 0). Delays every 2nd step by swing * half a step - 0.67 lands near a triplet feel. |
| `retrigger-mode` | Choice |  | GUI properties | 0 = Restart (clock + cycle reset on the first note of a new gesture; first step fires immediately), 1 = Grid (synced: steps lock to host-PPQ multiples, needs a moving transport; free: a free-running clock notes join mid-cycle) |
| `delay-input-for-settle` | Choice |  | GUI properties | 0 = off, 1 = on (default). Defers in-range input notes by ~one buffer + 5ms so message-thread parameter changes (rate, direction, pattern, ...) driven from same-sample MIDI triggers have time to settle before the arp's first step reads them. Adds 2x buffer worth of latency to the arp's first step; leave on unless you need bit-tight first-step response and aren't automating arp parameters alongside input notes. |

### Mseg

Multi-segment envelope generator (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `mseg-uid` | Choice |  | UIDs | UID of this Mseg |
| `envelope` | Choice |  |  | Pool envelope supplying the transfer curve (mseg1..mseg16). Bind an EnvelopeEditor to the same name to edit the shape. Empty = identity passthrough (y = x). Multiple Msegs may share one curve. |
| `input-buffer-uid` | Choice |  | UIDs | Read MIDI from this named cable instead of the main stream. Empty = main. The producer writing this cable must sit at a lower position than this object. |
| `output-buffer-uid` | Choice |  | UIDs | Write this object's MIDI to this named cable instead of the main stream. Empty = main. Cross-buffer writes leave the source intact. |
| `merge-midi-output` | Toggle |  |  | Cross-buffer write to a cable/stream other than the source: 0 = overwrite the destination, 1 = add onto it (combiner legs 2+). |
| `position` | Choice |  | GUI properties | Band-local processing order (0-based; lower numbers run first within the band). Literal or property. |
| `process-band` | Choice |  |  | Processing band (enum). before_triggers = runs before the trigger scan (output can drive triggers); after_triggers = default; after_sequencers = runs after the sequencer stage. Empty/unknown = after_triggers. |
| `enabled` | Choice |  | GUI properties | Master bypass (0 = off: input passes untransformed, 1 = on; default 1). Literal or property. |
| `input-cc` | Choice |  | GUI properties | CC path input: CC number to shape (0-127). -1 (default) = CC path off. Each matching CC value is mapped x = value/127 through the curve and re-emitted per output-cc / pitchbend-out. Literal or property. |
| `output-cc` | Choice |  | GUI properties | CC path output: CC number for the shaped copy (0-127). -1 (default) = re-emit on the input CC number. Literal or property. |
| `input-polyphonic-aftertouch-channel` | Choice |  | GUI properties | Poly aftertouch path input: MIDI channel of the poly AT to shape (1-16; empty/0 = path off). Each matching event's VALUE is mapped x = value/127 through the curve and re-emitted with its note number preserved, so shaping stays per-note. The channel is the selector - midi-channel does not filter this path. Sample-accurate, like the CC path. Literal or property. |
| `output-polyphonic-aftertouch-channel` | Choice |  | GUI properties | Poly aftertouch path output: channel for the shaped copy (1-16). Empty/0 (default) = re-emit on the input channel. With consume-mode 0 a different output channel duplicates the source onto the new channel (copy); with mode 1 it moves it. Same-channel shaping should use consume-mode 1. Always emitted as 7-bit poly AT - pitchbend-out does not apply to this path. Literal or property. |
| `midi-channel` | Choice |  | GUI properties | CC path only: MIDI input-channel filter (0 = all channels, default) and shaped-output channel tag (with 0 the shaped copy keeps the source CC's channel). Does not apply to the poly aftertouch path, where the channel is the selector. Literal or property. |
| `consume-mode` | Choice |  | GUI properties | 0 (default) = pass the source CC/poly AT AND emit the shaped copy. 1 = replace: block the source, emit only the shaped copy. Non-matching MIDI always passes. Literal or property. |
| `input-value` | Choice |  | GUI properties | Value path input: property name read as x (clamped 0-1) and mapped through the curve every block. Empty = value path off. Ref-only - a literal input makes no sense. |
| `output-value` | Choice |  | GUI properties | Value path output: property name that receives the mapped value (throttled to refresh-hz on the message thread, deduplicated). |
| `parameter` | Choice |  | plugin parameters | Value path output: plugin parameter driven by the mapped value via setValueNotifyingHost. With min/max authored the value is treated as a real-world parameter value; otherwise as normalised 0-1. |
| `bipolar` | Choice |  | GUI properties | 0 (default) = curve output y stays 0..1. 1 = y remapped to -1..1 before min/max - pairs with min/max for bipolar property shaping. On the poly aftertouch and pitchbend paths negative y clamps to 0 at emission. Literal or property. |
| `pitchbend-enable` | Choice |  | GUI properties | Pitchbend path: 0 = off (default), 1 = on. A matching 14-bit pitchbend is shaped through the curve (x = value/16383, so 0.5 = centre; invert-input applies) and re-emitted as 14-bit pitchbend. Honours midi-channel (input filter + output tag; 0 = all channels, keep source) and consume-mode (0 = pass source + shaped copy, 1 = replace) exactly like the CC path. min/max and bipolar apply via the shared output map; an identity curve is an exact passthrough. Independent of the CC, poly aftertouch and value paths. Literal or property. |
| `min-value` | Choice |  | GUI properties | Output range low. Authoring min or max maps y into [min, max] (LFO semantics) and switches the parameter write to real-world values. Empty = raw y. Literal or property. |
| `max-value` | Choice |  | GUI properties | Output range high. See min-value. Literal or property. |
| `invert-input` | Choice |  | GUI properties | 0 = off (default), 1 = x becomes 1-x - mirrors the curve horizontally without redrawing it. Literal or property. |
| `refresh-hz` | Number |  |  | Message-thread rate for the value-path property/parameter writes (default 60). The CC and poly aftertouch paths are sample-accurate and unaffected. |
| `playhead-position-value` | Choice |  | GUI properties | Property that receives this Mseg's current input x (0..1), published at refresh-hz. Bind an EnvelopeEditor's playhead-position-value to the same property to show where on the curve the input sits. Each Mseg can feed its own property, so multiple editors track independently. |

## DSP

### AudioCollection

Bind an audio collection's RNBO buffers and module container (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `collection-def` | Choice |  |  | The collection this item configures, by def name |
| `slots-RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer holding the signal slots |
| `routing-RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer holding the routing entries |
| `active-RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer holding the active flags |
| `container-id` | Text |  |  | Id of the view containing this collection's module nodes. Empty: this item's parent view |

### SendValueToRNBO

Write a property value into an RNBO parameter or buffer (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `value-to-send` | Choice |  | GUI properties | Value that is sent to RNBO when it changes |
| `rnbo-port-number` | Number |  |  | RNBO inport number to send the value to |
| `initialize` | Number |  |  | Initial value sent to the RNBO port on load |

### SaveRNBOBuffer

Save an RNBO buffer's contents to disk (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer to save |
| `trigger-value` | Choice |  | GUI properties | Triggers save when value crosses above 0.5 |
| `file-path` | Text |  |  | Output folder path (leave empty to show file chooser) |
| `start-value` | Choice |  | GUI properties | Start frame in the buffer (literal number or dynamic value, default 0) |
| `length-value` | Choice |  | GUI properties | Number of frames to save (literal number or dynamic value, default all) |

### LoadRNBOSnapshot

Load a saved DSP state snapshot (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `trigger-load-value` | Choice |  | GUI properties | PGM value that triggers snapshot load when it goes above 0 |
| `preset-file` | Choice |  |  | BinaryData 'JSON' or '.maxsnap' file containing the RNBO snapshot |
| `snapshot` | Choice |  |  | Snapshot to load from the JSON file |
| `patch-index` | Number | 0 |  | RNBO patch index (0 = default, for future multi-patch support) |
| `initialise` | Toggle | 0 |  | Load this snapshot once when the plugin first instantiates |

### SendMidiToRNBO

Send MIDI events into the RNBO patch (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `midi-state-index` | Number |  |  | MIDI state index to read note data from |
| `rnbo-port-number` | Number |  |  | First RNBO port number (uses 3 consecutive: count, list, done) |
| `send-trigger` | Choice |  | GUI properties | PGM value that triggers sending MIDI data to RNBO |
| `write-to-file` | Toggle |  |  | Also write MIDI data to a WAV file for use in Max/gen~ |
| `file-path` | Text |  |  | Folder path to write WAV files (filename from sequence preset name) |

## Samples

### SamplePanel

A menu for loading samples (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer associated with this sample panel |
| `sample-manager-index` | Number |  |  | Index of the sample manager to use |
| `justification` | Choice |  |  | Text alignment of the sample name display |
| `text-padding` | Number |  |  | Padding around the sample name text in pixels |
| `dont-save-with-preset` | Toggle |  |  | Exclude this sample from preset save and recall |
| `audition-MIDI-note` | Number |  |  | MIDI note number used to audition samples (-1 to disable) |

Colours: `combo-background`, `combo-text`, `combo-outline`, `combo-button`, `combo-arrow`, `combo-focused-outline`, `combo-menu-background`, `combo-menu-background-highlight`, `combo-menu-text`, `combo-menu-text-highlight`

### SampleDropper

Drop target that loads samples (Toybox, advanced (hidden from user add menus))

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `RNBO-buffer` | Choice |  | RNBO buffers | RNBO buffer to load the dropped sample into |
| `enable-mouse-value` | Choice |  | GUI properties | Value that enables or disables mouse interaction |
| `corner-radius` | Number |  |  | Corner radius of the drop zone in pixels |

Colours: `colour`

## Other

### Comment

Text note shown only on the canvas (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `text` | Text |  |  | Text shown on the canvas |
| `font-size` | Number | 18 |  | Sets the text size in points (default 18) |

### Arrow

Curved arrow shown only on the canvas (Toybox)

| Property | Type | Default | Options | Description |
|---|---|---|---|---|
| `line-width` | Number | 2.5 |  | Sets the line thickness in pixels (default 2.5) |
| `direction` | Choice | pDirectionOptions [3] | Up, Down, Left, Right | Sets which way the arrow head points |
| `side` | Choice | pSideOptions [3] | Left, Right, Top, Bottom | Sets the box edge the head sits against (Left or Right for Up and Down, Top or Bottom for Left and Right) |

<!-- END OF TOYBOX-GUI-LIBRARY -->
