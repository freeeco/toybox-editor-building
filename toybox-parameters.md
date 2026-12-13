# Toybox Plugin Parameters

The plugin parameters that each Toybox plugin's own GUI shows, with the control that shows them and its tooltip. Use these ids wherever a guide asks for a `parameter`: a panel engine that should start on a parameter, a knob on a custom GUI (`toybox-gui.md`), or a `PARAM` line in a preset.

A parameter's range and units are its own: a panel parameter chooser publishes them (`destination-min` / `destination-max`), and LFO, Envelope and Generator `min-value` / `max-value` are in those units. If you only need a sound's main controls, the tooltip says what each one does. Parameters not listed here (internal settings) also appear as `PARAM` lines in the preset templates in `templates/`.

Generated from each plugin's GUI definition. Ids with a `/` (such as `autotune/depth`) are normal ids.

## Thump One

| Parameter | Control on the plugin's GUI | What it does |
|---|---|---|
| `allow_held_notes` | ImageButton | Allow Held Notes To Finish: When enabled any notes that are currently playing will be allowed to finish naturally when switching between sequences |
| `always_snap_scale` | ImageButton | Always Snap To Scale: When enabled, the notes in the sequences will always be snapped to the chosen scale, even if they aren't transposed when triggering the sequences with MIDI |
| `attack_time` | Slider | Attack: Sets the speed for the first 20% of the envelope |
| `capture_bars` | PopupMenu | Capture Bars: Sets how many bars the capture function captures. 'All' = everything that was played. 'Last' = just the last bar. 'Last 2' = the last 2 bars. 'Last 4' = the last 4 bars |
| `decay_time` | Slider | Decay: Sets the speed for the remaining 80% of the envelope |
| `enable_sequence_id` | View |  |
| `expression_dice_mode` | ImageButton | Expression Dice Mode: When enabled the per-note expression levels will apply a set amount of randomisation to that expression, rather than setting the expression directly |
| `glide` | Slider | Glide: Causes the notes to smoothly slide from one pitch to the next |
| `key` | PopupMenu | Key: Sets the key to be used when the sequences are transposed. When Scale Snap is enabled, drawing and editing tools snap notes to this key |
| `key_scale` | PopupMenu | Scale: Sets the scale used when sequences are transposed. When Scale Snap is enabled, drawing and editing tools snap notes to this scale |
| `kick_bypass` | ImageButton | Bypass Kick: Bypasses the Kick engine |
| `l1_detune` | Slider | Detune: Detunes the voices of the supersaws. If Layer Mode is set to ‘Noise’ then this control adjusts the amount of ‘static’; if Layer Mode is ‘FM’ then this control sets the amount of feedback in the FM algorithm |
| `l2_filter` | Slider | Filter: Adjusts the filter amount |
| `launch_quantize` | PopupMenu | Trigger Quantize: Quantises MIDI sequence triggering |
| `layer_bypass` | ImageButton | Bypass Layer: Bypasses the Layer engine |
| `layer_level` | Slider | Level: Controls the volume of the Layer engine |
| `layer_mode` | Slider | Select Mode: Selects the mode for the Layer engine. The first 10 modes make adjustments to the intervals between the 2 supersaw notes and also change the amount of internal FM modulation from the Kick engine, adding some extra dirt to the sound. There are 2 extra modes: ‘Noise’, a simple noise oscillator with a control for ‘static’ and ‘FM’ a simple FM operator with feedback that is connected to the output of the Kick engine |
| `legato` | PopupMenu | Legato: When enabled and monophonic mode is on, overlapping MIDI notes will not re-trigger the envelopes, allowing overlapping notes to smoothly transition between pitches. When 'Slide' is selected the 'Glide' control (below) will only affect the notes that are overlapping each other |
| `lock_sequencer` | ImageButton | Lock Sequencers: When enabled the sequencers will always be enabled even when they are not visible. You can also enable Lock Sequencers by clicking on the LED on the Show Sequences button on the front panel |
| `master_pitch` | Slider | Master Pitch: Adjusts the pitch of the entire sound |
| `master_volume` | Slider | Master Volume: Adjusts the volume of the entire sound |
| `max_snapshots` | PopupMenu | Maximum Snapshots: Sets the maximum number of snapshots |
| `midi_playback` | ImageButton | MIDI Notes Trigger Sequences: When enabled incoming MIDI notes can be used to start and stop the sequences |
| `p1_punch` | Slider | Punch: Controls the amount of pitch modulation from the MSEG assigned to this control |
| `p2_wt_pos` | Slider | Wavetable Position: Sets the playback position of the wavetable used for the Kick engine’s main oscillator |
| `p3_drive` | Slider | Drive: Controls the amount of saturation. This control has an effect on both engines |
| `p4_buzz` | Slider | Buzz: Adds a buzzy, grinding sound on top of the kick simulating a torn speaker cone |
| `p5_level` | Slider | Level: Controls the volume of the Kick engine |
| `pitchbend_range` | PopupMenu | Pitchbend Range: Sets the maximum number of semitones that the pitchbend wheel can bend the notes up or down |
| `quantize` | ImageButton | Grid Snapping: When enabled notes will snap to a grid when they are edited |
| `randomize` | ImageButton | Randomize / Mutate Preset: Clicking here will re-apply the last used 'randomize' function from the presets menu (either 'Randomize Preset' or 'Mutate Preset') |
| `randomize_all` | ImageButton | Randomize / Mutate Preset: Clicking here will re-apply the last used 'randomize' function from the presets menu (either 'Randomize Preset' or 'Mutate Preset'). Envelope nodes will be included in the randomization |
| `reset_oscillators` | ImageButton | MIDI Resets Oscillators: When enabled, incoming MIDI notes will cause the phase of the oscillators to reset |
| `scale_snap` | ImageButton | Scale Snapping: When enabled notes will snap to the currently selected scale when they are edited |
| `show_panels_view` | ImageButton | Keyboard / Panel View: Switches the Utility Strip between the on-screen keyboard and the panel view |
| `smooth` | Slider | Smooth: Adds a small amount of smoothing to the ‘LEVEL’ envelopes to remove unwanted clicks at the start of the sound. Turn off ‘MIDI RESETS OSCILLATORS’ to reduce clicks further if desired |
| `smooth_parameters` | Slider | Parameter Smoothing: Sets the amount of parameter smoothing |
| `stereo_mode` | ImageButton | Stereo Kick Engine: When enabled the Kick engine will be affected by the 'STEREO WIDTH' control. If disabled the Kick engine will always be mono |
| `stereo_width` | Slider | Stereo Width: Widens the stereo image by subtly chorusing and detuning the left and right channels |
| `t1_pitch` | Slider | Pitch: Adjusts the pitch of the Kick engine |
| `t2_select_buffer` | Slider | Select Wavetable: Selects the wavetable used for the Kick engine’s main oscillator |
| `t3_filter` | Slider | Drive Filter: Adjusts the amount of filtering in the drive section. This control has an effect on both engines |
| `t4_buzz_filter` | Slider | Buzz Tone: Adjusts the tone of the buzz sound |
| `t5_fm_depth` | Slider | FM: Modulates the frequency of the Kick engine using an oscillator to produce a richer tone |
| `trigger_legato` | ImageButton | Trigger Legato: When enabled, playing overlapping notes will not cause the sequence to restart when MIDI triggers are enabled |
| `velocity_depth` | Slider | Velocity Depth: Sets how much MIDI velocity affects the selected destination |
| `velocity_dest` | PopupMenu | Velocity Modulation Destination: Allows you to choose a destination to modulate using the velocity of incoming MIDI notes |
| `velocity_mode` | PopupMenu | Velocity Mode: Selects 1 of 5 different modes for interpreting the sequences's velocity value: Normal - Velocity plays exactly as set Dice Mode Upwards - Velocity randomises between 1 and the set value. Louder notes have more variation, quieter notes stay quiet Dice Mode Downwards - Velocity randomises between the set value and 127. Quieter notes have more variation; louder notes stay loud Dice Mode Bidirectional - Velocity randomises between the set value and 64. All notes drift toward the middle Probability Mode - Set velocity becomes hit probability. Notes either fire at full level or drop entirely |
| `velocity_vol` | Slider | Velocity To Volume: Sets how much MIDI velocity affects the volume of the sound |

Macros: `macro_knob_1` to `macro_knob_32`, `macro_select_1` to `macro_select_32` and `macro_button_1` to `macro_button_32`, free plugin parameters (0 to 1 for knobs) that panels and patches bind their controls to.

## Buzz Zone

| Parameter | Control on the plugin's GUI | What it does |
|---|---|---|
| `FM` | Slider | Oscillator Modulation Depth: Sets the amount of modulation from a separate modulation oscillator (or sets the amount of 'phase distortion' if a phase distortion mode is selected). The pitch of the modulation oscillator is set using the 'Oscillator Modulation Ratio' knob below. The Oscillator Modulation Mode can be set by clicking on the small triangle next to the 'Oscillator Modulation Ratio' knob |
| `FM_pitch` | Slider | Oscillator Modulation Ratio: Sets the ratio between the Modulation oscillator's frequency and the main oscillator's frequency |
| `aftertouch_depth` | Slider | Aftertouch Depth: Sets how much MIDI aftertouch messages affect the selected destination |
| `aftertouch_dest` | PopupMenu | Aftertouch Modulation Destination: This menu allows you to choose a destination to modulate using MIDI aftertouch messages |
| `aftertouch_invert` | ImageButton | Invert Modulation: When enabled (arrow points downwards) the modulation will be applied negatively to the selected destination (decreasing rather than increasing its value) |
| `allow_held_notes` | ImageButton | Allow Held Notes To Finish: When enabled any notes that are currently playing will be allowed to finish naturally when switching between sequences |
| `always_play1` | ImageButton |  |
| `always_play2` | ImageButton |  |
| `always_play3` | ImageButton |  |
| `always_play4` | ImageButton |  |
| `always_play5` | ImageButton |  |
| `always_play6` | ImageButton |  |
| `always_snap_scale` | ImageButton | Always Snap To Scale: When enabled, the notes in the sequences will always be snapped to the chosen scale, even if they aren't transposed when triggering the sequences with MIDI |
| `attack_mode` | ImageButton | Analog Attack: Gives the initial attack a smoother, more analog shape |
| `attack_time` | Slider | Speed: Controls the playback speed of the envelopes. Click on the small triangle to the right of the knob to select the synchronization mode for looped envelopes |
| `capture_bars` | PopupMenu | Capture Bars: Sets how many bars the capture function captures. 'All' = everything that was played. 'Last' = just the last bar. 'Last 2' = the last 2 bars. 'Last 4' = the last 4 bars |
| `chord_mode` | PopupMenu | Harmony Oscillator Mode: Selects the mode of the Harmony Oscillator, by setting different intervals (relative differences in pitch) for the harmony voice, or using the Harmony Oscillator to modulate the Main Oscillator in various ways. Sub and Low Sub modes layer a low Sub Oscillator over the Main Oscillator for a low 'deep sub' sound. The Sub Routing submenu sets how the Sub Oscillator (Sub or Low Sub modes only) is routed through the plugin, either directly to the outputs, through the filter section, through the phase distortion section, or through both sections |
| `detune` | Slider | Unison Detune: Detunes the voices of the unison effect. If the Harmony Oscillator Mode is set to 'Unison' then this control also detunes the pitch of the harmony oscillator for extra thickness! |
| `disable_engine` | ImageButton | Disable Engine: Turns off Buzz Zone's synthesis engine leaving the MIDI Sequencers, audio collections and GUI active |
| `enable_sequence_id` | ImageButton | Sequence Select: Selects the current sequence for editing. Double-click to capture the last played MIDI notes into this sequence. Hold Option/Alt and double-click to capture and merge with the current sequence instead. Drag and drop between thumbnails to copy sequences. Use the sequence menu (small triangle) to load/save sequence presets and perform editing functions |
| `env7_retrig_sample` | ImageButton | Envelope Restarts Sample: When enabled the sample is restarted whenever the envelope loops back to the beginning (with 'Loop' mode enabled) |
| `env7_retrig_sampleb` | ImageButton | Envelope Restarts Sample: When enabled the sample is restarted whenever the envelope loops back to the beginning (with 'Loop' mode enabled) |
| `env8_retrig_sample` | ImageButton | Envelope Restarts Sample: When enabled the sample is restarted whenever the envelope loops back to the beginning (with 'Loop' mode enabled) |
| `env8_retrig_sampleb` | ImageButton | Envelope Restarts Sample: When enabled the sample is restarted whenever the envelope loops back to the beginning (with 'Loop' mode enabled) |
| `env9_retrig_sample` | ImageButton | Envelope Restarts Sample: When enabled the sample is restarted whenever the envelope loops back to the beginning (with 'Loop' mode enabled) |
| `env9_retrig_sampleb` | ImageButton | Envelope Restarts Sample: When enabled the sample is restarted whenever the envelope loops back to the beginning (with 'Loop' mode enabled) |
| `env_bank_b_depth` | Slider | Envelope Bank Crossfade: Crossfades between Envelope Bank A and Envelope Bank B |
| `expression_dice_mode` | ImageButton | Expression Dice Mode: When enabled the per-note expression levels will apply a set amount of randomisation to that expression, rather than setting the expression directly |
| `extra_expressions` | PopupMenu | Extra Expressions: Use this menu to select one of the extra per-note expressions to edit |
| `feedback` | Slider | FM Feedback: Controls the amount of internal FM 'feedback' |
| `filter` | Slider | Filter: Sets the cutoff frequency of the synth engine's filter |
| `filter_select` | PopupMenu | Filter Model: Selects the filter model |
| `glide` | Slider | Glide: Causes the notes to smoothly slide from one pitch to the next |
| `global_tuning` | PopupMenu | Global Tuning: Select the tuning system applied to all notes. Historical temperaments, just intonation, world tunings etc. Use Key to set the root note |
| `harmony` | Slider | Harmony Level: Sets the level of the harmony oscillator. Click on the small triangle to the right of the knob to select the Harmony Oscillator Mode |
| `hq_filters` | ImageButton | High Quality Filters: Use high quality filter algorithms. Disable this if you want to use less CPU resources |
| `key` | PopupMenu | Key: Sets the key to be used when the sequences are transposed. When Scale Snap is enabled, drawing and editing tools snap notes to this key |
| `key_scale` | PopupMenu | Scale: Sets the scale used when sequences are transposed. When Scale Snap is enabled, drawing and editing tools snap notes to this scale |
| `keytrack` | Slider | Filter Key-tracking: Controls the amount that the cutoff frequency of the filters (both engines) follows the pitch of the incoming MIDI notes |
| `launch_quantize` | PopupMenu | Trigger Quantize: Quantizes MIDI sequence triggering |
| `legato` | PopupMenu | Legato: When enabled and monophonic mode is on, overlapping MIDI notes will not re-trigger the envelopes, allowing overlapping notes to smoothly transition between pitches. When 'Slide' is selected the 'Glide' control (below) will only affect the notes that are overlapping each other |
| `lock_sequencer` | ImageButton | Sequencer Playback Mode: Lit when the sequencers follow the host transport, unlit when they are triggered by incoming MIDI notes. This button is a shortcut for the 'Sequencer Playback Mode' menu on the Options page |
| `loop_mode1` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode1b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode2` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode2b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode3` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode3b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode4` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode4b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode5` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode5b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode6` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode6b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode7` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode7b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode8` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode8b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode9` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_mode9b` | ImageButton | Loop Envelope: Loops the currently displayed envelope. Use the control below the button to increase or decrease the speed |
| `loop_speed1` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed1b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed2` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed2b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed3` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed3b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed4` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed4b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed5` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed5b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed6` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed6b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed7` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed7b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed8` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed8b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed9` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `loop_speed9b` | Slider | Loop Speed: Drag up or down to increase or decrease the speed |
| `main_tab_selected` | GlowingRadioButton | Select Envelope / Expression: Displays the MSEG (Multi-Segment Envelope Generator) or the sequence's per-note expression for the control below |
| `master_pitch` | Slider | Master Pitch: Adjusts the pitch of the entire sound |
| `master_volume` | Slider | Master Volume: Adjusts the volume of the entire sound |
| `max_poly` | PopupMenu | Polyphony: Sets the maximum number of notes that can be played. In 'Stack 3' mode 3 voices play simultaneously, in 'Stack 5' mode all 5 voices play simultaneously |
| `max_snapshots` | PopupMenu | Maximum Snapshots: Sets the maximum number of snapshots |
| `midi_playback` | ImageButton | MIDI Notes Trigger Sequences: When enabled incoming MIDI notes can be used to start and stop the sequences |
| `mirror_mode` | PopupMenu | Mirror Mode: Repeats or mirrors ranges of MIDI notes across the keyboard range. Off = full range of MIDI notes. Repeat = depending on the polyphony setting the ranges of MIDI notes are repeated across the whole keyboard, so for example if polyphony is set to 5 then there will be 5 2-octave note ranges spread across the keyboard, each of the 5 note ranges will have the same pitch, perfect if you want 5 stacked basslines all playing the same notes at the same time. Mirror = same as Repeat except even numbered ranges will have their notes reversed in direction: playing higher keys on the keyboard will result in lower notes being heard! This is definitely a more experimental mode! |
| `modwheel_depth` | Slider | Modwheel Depth: Sets how much MIDI modwheel messages affect the selected destination |
| `modwheel_depth2` | Slider | Modwheel Depth: Sets how much MIDI modwheel messages affect the selected destination |
| `modwheel_dest` | PopupMenu | Modwheel Modulation Destination: This menu allows you to choose a destination to modulate using MIDI modwheel messages |
| `modwheel_dest2` | PopupMenu | Modwheel Modulation Destination: This menu allows you to choose a destination to modulate using MIDI modwheel messages |
| `modwheel_invert` | ImageButton | Invert Modulation: When enabled (arrow points downwards) the modulation will be applied negatively to the selected destination (decreasing rather than increasing its value) |
| `modwheel_invert2` | ImageButton | Invert Modulation: When enabled (arrow points downwards) the modulation will be applied negatively to the selected destination (decreasing rather than increasing its value) |
| `mono_fx/effect_depth` | Slider | Effects Depth: Sets the amount of reverb or effect applied to the sound. Click on the small triangle to the right of the knob to select the reverb model or type of effect |
| `mono_fx/effect_select` | PopupMenu | Effect Select: Selects the reverb model or type of effect |
| `notes_stop_envs` | ImageButton | Note Offs Stop Envelopes: When enabled the MSEG (Multi-Segment Envelope Generator) envelopes will stop when MIDI notes are released |
| `offset` | Slider | Harmony Position Offset: Offsets the wavetable playback position of the harmony oscillator |
| `osc_mod_mode` | PopupMenu | Oscillator Modulation Mode: Selects the oscillator modulation mode (FM, amplitude modulation, phase distortion etc). If one of the phase distortion modes is selected the 'Oscillator Modulation Ratio' knob can still be used to apply some additional FM modulation to the oscillator |
| `pitch` | Slider | Synth Pitch: Adjusts the pitch of the Synth engine |
| `pitchbend_depth` | Slider | Pitchwheel Depth: Sets how much MIDI pitchbend messages affect the selected destination |
| `pitchbend_dest` | PopupMenu | Pitchwheel Modulation Destination: This menu allows you to choose a destination to modulate using MIDI pitchbend messages |
| `pitchbend_invert` | ImageButton | Invert Modulation: When enabled (arrow points downwards) the modulation will be applied negatively to the selected destination (decreasing rather than increasing its value) |
| `pitchbend_mode` | PopupMenu | Pitchbend Mode: Sets how the synth responds to incoming MIDI pitchbend messages on different MIDI channels. Normal = The synth responds globally to pitchbend messages on any channel. Voice = pitchbend messages on channel 1 are applied globally to the synth, pitchbend messages on channel 2 to 6 are applied to each of the polyphonic voices independently. Note = pitchbend messages on channel 1 are applied globally to the synth, pitchbend messages on channel 2 to 13 are applied to each note (C, C#, D, D#, E, F etc) independently |
| `pitchbend_range` | PopupMenu | Pitchbend Range: Sets the maximum number of semitones that the pitchbend wheel can bend the notes up or down |
| `position` | Slider | Position: Sets the current wavetable playback position |
| `quantize` | ImageButton | Grid Snapping: When enabled notes will snap to a grid when they are edited |
| `randomize` | ImageButton | Randomize / Mutate Preset: Clicking here will re-apply the last used 'randomize' function from the presets menu (either 'Randomize Preset' or 'Mutate Preset') |
| `randomize_all` | ImageButton | Randomize / Mutate Preset: Clicking here will re-apply the last used 'randomize' function from the presets menu (either 'Randomize Preset' or 'Mutate Preset'). Envelope nodes will be included in the randomization |
| `release_dest` | PopupMenu | Release Destination: Sets the destination for the 'Release' circuit. The release circuit controls the depth of the destination's MSEG (Multi-Segment Envelope Generator) |
| `release_time` | Slider | Release: Controls how fast the sound decays after a key has been released |
| `reset_oscillators` | ImageButton | MIDI Resets Oscillators: When enabled, incoming MIDI notes will cause the phase of the oscillators to reset |
| `resonance` | Slider | Resonance: Controls the resonance of the filter |
| `root_play` | ImageButton | Play: Starts or stops sequence playback (only in 'standalone' mode) |
| `root_tempo` | Slider | Tempo: Sets the default tempo of the sequences (only in 'standalone' mode) |
| `sample_FM` | Slider | FM Depth: Sets the amount of FM-style modulation (from the output of the Synth engine) |
| `sample_bypass` | ImageButton | Bypass Sample: Bypasses the Sample engine |
| `sample_detune` | Slider | Detune: Detunes two layered sample voices for a thicker, chorus-like effect |
| `sample_drive` | Slider | Drive: Controls the amount of drive |
| `sample_filter` | Slider | Filter: Sets the cutoff frequency of the Sample engine's filter |
| `sample_filter_select` | PopupMenu | Filter Model: Selects the filter model |
| `sample_keytrack` | ImageButton | Samples Follow Pitch: When disabled, the pitch of the samples will be fixed, whatever note is played |
| `sample_level` | Slider | Sample Level: Sets the level of the Sample engine |
| `sample_pitch` | Slider | Sample Pitch: Adjusts the pitch of the Sample engine |
| `scale_snap` | ImageButton | Scale Snapping: When enabled notes will snap to the currently selected scale when they are edited |
| `sequence_speed1` | Slider | Sequence Speed: Controls the playback speed of the selected sequence when ‘MIDI Notes Trigger Sequences’ is enabled |
| `sequence_speed2` | Slider | Sequence Speed: Controls the playback speed of the selected sequence when ‘MIDI Notes Trigger Sequences’ is enabled |
| `sequence_speed3` | Slider | Sequence Speed: Controls the playback speed of the selected sequence when ‘MIDI Notes Trigger Sequences’ is enabled |
| `sequence_speed4` | Slider | Sequence Speed: Controls the playback speed of the selected sequence when ‘MIDI Notes Trigger Sequences’ is enabled |
| `sequence_speed5` | Slider | Sequence Speed: Controls the playback speed of the selected sequence when ‘MIDI Notes Trigger Sequences’ is enabled |
| `sequence_speed6` | Slider | Sequence Speed: Controls the playback speed of the selected sequence when ‘MIDI Notes Trigger Sequences’ is enabled |
| `show_env_bank_b` | ImageButton | Select Envelope Bank B: This button selects an alternative bank of all 9 envelopes. This bank can also be enabled using the velocity, modwheel and aftertouch modulation destinations on the options page |
| `show_panels_view` | ImageButton | Keyboard / Panel View: Switches the Utility Strip between the on-screen keyboard and the panel view |
| `show_sequencer` | ImageButton | Show Sequencers: Shows the sequence editors |
| `smooth_parameters` | Slider | Smooth Parameters: Sets the amount of parameter smoothing |
| `snapshot_cc` | PopupMenu | Select Snapshot: Enables selecting of the parameter snapshots using MIDI CC messages |
| `stack_mode_detune` | Slider | Stack And Mirror Detune: Sets the amount the individual stacked voices are detuned when either Stack 3 or Stack 5 is selected in the Polyphony menu or when a Mirror Mode is enabled |
| `stereo_width` | Slider | Stereo Width: Widens the stereo image by panning the synth and sample voices left and right |
| `sync_mode` | PopupMenu | Looping Envelope Sync Mode: This menu allows you to select one of six different synchronization modes for looping envelopes: Off = no synchronization Free = free-running Retrigger = synced to the host tempo and retriggered by MIDI Locked = locked to the host's transport Pitch = synchronised to the pitch of incoming MIDI notes Chaos = driven by a chaotic signal |
| `synth_bypass` | ImageButton | Bypass Synth: Bypasses the Synth engine |
| `synth_level` | Slider | Synth Level: Sets the level of the Synth engine |
| `trigger_legato` | ImageButton | Trigger Legato: When enabled playing overlapping notes will not cause the sequence to restart when MIDI triggers are enabled |
| `unison` | Slider | Unison: Sets the amount of unison effect. The unison effect blends together an additional six detuned copies of the wavetable oscillator to create a thick, chorus-like effect. Use the lower 'Detune' knob to set the amount of detuning |
| `unison_chord` | PopupMenu | Unison Chord: Spreads out the pitches of the 6 unison voices to form a chord. The Destination submenu sets which oscillator the chord is applied to. When the Harmonic Tuning menu item is enabled, notes in the chord land exactly at perfect intervals |
| `unison_chord_depth` | Slider | Unison Chord Depth: Sets the depth of the chord pitches, gradually bending into the destination chord |
| `velocity_depth` | Slider | Velocity Depth: Sets how much MIDI velocity affects the selected destination |
| `velocity_dest` | PopupMenu | Velocity Modulation Destination: This menu allows you to choose a destination to modulate using the velocity of incoming MIDI notes |
| `velocity_invert` | ImageButton | Invert Modulation: When enabled (arrow points downwards) the modulation will be applied negatively to the selected destination (decreasing rather than increasing its value) |
| `velocity_mode` | PopupMenu | Velocity Mode: Selects 1 of 5 different modes for interpreting the sequences's velocity value: Normal - Velocity plays exactly as set Dice Mode Upwards - Velocity randomises between 1 and the set value. Louder notes have more variation, quieter notes stay quiet Dice Mode Downwards - Velocity randomises between the set value and 127. Quieter notes have more variation; louder notes stay loud Dice Mode Bidirectional - Velocity randomises between the set value and 64. All notes drift toward the middle Probability Mode - Set velocity becomes hit probability. Notes either fire at full level or drop entirely |
| `velocity_vol` | Slider | Velocity To Volume: Sets how much MIDI velocity affects the volume of the sound |

Macros: `macro_knob_1` to `macro_knob_32`, `macro_select_1` to `macro_select_32` and `macro_button_1` to `macro_button_32`, free plugin parameters (0 to 1 for knobs) that panels and patches bind their controls to.

## Mega Tune

| Parameter | Control on the plugin's GUI | What it does |
|---|---|---|
| `autotune/depth` | Slider | Depth: Sets how much correction is applied |
| `autotune/detune` | Slider | Detune: Shifts the corrected pitch up or down, in cents |
| `autotune/flex` | Slider | Flex: Leaves pitch movement near the target note uncorrected, keeping slides and vibrato |
| `autotune/flex_knee` | Slider | Flex Knee: Sets how gradually the Flex control takes effect |
| `autotune/gate` | Slider | Gate: Sets the input level below which the pitch tracker stops listening |
| `autotune/hold_ms` | Slider | Hold: Sets how long, in ms, a new note must last before the correction moves to it |
| `autotune/humanize` | Slider | Humanize: Lets sustained notes settle slowly, so long notes sound less robotic |
| `autotune/humanize_final_speed` | Slider | Final Speed: Sets the correction speed reached on long held notes |
| `autotune/humanize_full_ms` | Slider | Full Time: Sets how long, in ms, the correction takes to reach full strength on a held note |
| `autotune/humanize_onset_ms` | Slider | Onset Time: Sets how long, in ms, a new note stays loose before the correction starts |
| `autotune/hysteresis_cents` | Slider | Hysteresis: Sets how far, in cents, the pitch must move before a new note is chosen |
| `autotune/key` | PopupMenu | Key: Sets the root note of the scale |
| `autotune/lockThresh` | Slider | Lock Threshold: Sets how sure the tracker must be before it locks onto a pitch |
| `autotune/max_semitones` | Slider | Max Jump: Sets the largest jump, in semitones, the correction will follow |
| `autotune/min_improve` | Slider | Min Improvement: Sets how much closer a new note must be before the correction switches to it |
| `autotune/pitch_enable_a` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_a_sharp` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_b` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_c` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_c_sharp` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_d` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_d_sharp` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_e` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_f` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_f_sharp` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_g` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_enable_g_sharp` | ImageButton | Bypass Note: Click to leave this note uncorrected (hatched) or correct it again |
| `autotune/pitch_include_a` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_a_sharp` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_b` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_c` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_c_sharp` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_d` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_d_sharp` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_e` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_f` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_f_sharp` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_g` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_include_g_sharp` | ImageButton | Scale Note: Click to add this note to the scale or take it out |
| `autotune/pitch_tune_a` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_a_sharp` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_b` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_c` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_c_sharp` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_d` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_d_sharp` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_e` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_f` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_f_sharp` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_g` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/pitch_tune_g_sharp` | Slider | Fine Tune: Drag up or down to retune this note, -100 to 100 cents |
| `autotune/previewSamples` | Slider | Preview Samples: Sets how many samples the tracker reads for its first quick guess |
| `autotune/previewThresh` | Slider | Preview Threshold: Sets how sure the quick guess must be before it is used |
| `autotune/scale` | PopupMenu | Scale: Sets which notes the correction pulls to |
| `autotune/show_pitch` | PropertyControl | Pitch Display: Shows the pitch of the input or of the corrected output |
| `autotune/slide_sensitivity` | Slider | Slide Sensitivity: Sets how easily slides between notes are followed rather than snapped |
| `autotune/smooth_capture_full` | Slider | Capture Full: Sets how close, in cents, to a note the smoothing pulls at full strength |
| `autotune/smooth_capture_in` | Slider | Capture In: Sets how far, in cents, from a note the smoothing starts to pull |
| `autotune/smooth_deadband` | Slider | Smooth Deadband: Sets the small pitch movement, in cents, that smoothing ignores |
| `autotune/smooth_humanize` | Slider | Smoothing: Smooths the change from loose to fully corrected |
| `autotune/smooth_select` | PropertyControl | Smoothing: Chooses fixed or variable smoothing of the correction |
| `autotune/speed` | Slider | Speed: Sets how fast notes are pulled to pitch |
| `autotune/speed_max` | Slider | Speed Max: Sets the correction speed with the Speed knob at its maximum |
| `autotune/speed_min` | Slider | Speed Min: Sets the correction speed with the Speed knob at its minimum |
| `autotune/trackSmooth` | Slider | Track Smoothing: Smooths the detected pitch before it is corrected |
| `autotune_editor_mode` | PropertyControl | Edit Mode: Chooses what the keyboard edits: the notes in the scale, notes left uncorrected, or the fine tuning of each note |
| `bypass_autotune` | ImageButton | Bypass: Turns the whole effect on or off |
| `output_gain` | Slider | Output Volume: Sets the output level |

Macros: `macro_knob_60` to `macro_knob_64`, `macro_select_60` to `macro_select_64` and `macro_button_60` to `macro_button_64` (the five Mode controls; see toybox-building.md B.4), plus `macro_blend` (0 to 100), `macro_formant` and `macro_shift` (-24 to 24 semitones). Used on the factory GUI: `macro_blend`, `macro_formant`, `macro_knob_60`, `macro_knob_61`, `macro_select_62`.

<!-- END OF TOYBOX-PARAMETERS -->
