# Ready-made knob filmstrips

Finished knob filmstrips to embed in a custom GUI preset (`toybox-gui.md` section 9a). Each is a PNG with 128 frames stacked top to bottom, the first frame at the minimum value, sweeping 300 degrees from 7 o'clock to 5 o'clock. They have no baked shadow, so they suit any panel colour: give the `Slider` its own shadow in the GUI.

`knobs.png` shows the first, middle and last frame of each, on a dark and a light panel.

| File | Look | Frame size | Sharpest shown at up to |
|---|---|---|---|
| `vintage_black_160.png` | Black fluted skirt, bright metal ring, satin black cap, white line pointer | 160 px | 80 px |
| `brass_ivory_240.png` | Brushed brass knurled skirt, domed ivory cap, dark brown line pointer | 240 px | 120 px |
| `brass_ivory_150.png` | The same, smaller file for smaller knobs | 150 px | 75 px |
| `chicken_head_cream_200.png` | Cream pointer-shaped "chicken-head" knob on a round base, black line (low contrast on cream panels: best on dark or mid tones) | 200 px | 100 px |
| `chrome_skirt_200.png` | Polished chrome skirt with a white line, black knurled cap, chrome centre | 200 px | 100 px |
| `soft_touch_200.png` | Matte dark rubber knob with an orange dot | 200 px | 100 px |

To use one (needs a way to run code):

1. Download it: `https://raw.githubusercontent.com/freeeco/toybox-editor-building/main/examples/knobs/<file>.png`
2. Embed it: `python3 tools/embed_resource.py "My Synth.preset" <file>.png`
3. Point the knobs at it: `<Slider ... filmstrip="<file>.png" num-filmstrip-images="128" .../>`

Reuse one file for every knob of a kind: each embedded file adds its size to the preset. Rendered with `tools/blender_knob.py` (vintage black) and the same Blender setup for the others.
