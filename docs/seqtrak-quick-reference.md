# SEQTRAK quick reference (OS V2.00)

A condensed, rewritten digest of the Yamaha SEQTRAK User Guide (OS V2.00), the Quick Operation
Guide and the essentials of the Data List, ordered for day-to-day use. Unofficial; check the
Yamaha manuals where accuracy matters.

**Conventions.** "Hold A + B" means keep A held, then press or turn B. Press-and-turn any knob
for coarse steps (one bar = 16 steps). Names match the panel printing; see
[controls-layout.md](controls-layout.md) for where each control sits.
REC = Record key · SD knob 1–4 = Sound Design knobs · SOUND PAGE / FX PAGE = the two
front-edge buttons · Drum keys 1–8 top row, 9–16 bottom row.

---

## 1. The model in one minute

- **Project** = one song. 8 stored, one loaded. Saves itself on power-off and project switch.
- **11 tracks**: 7 Drum (KICK, SNARE, CLAP, HAT 1, HAT 2, PERC 1, PERC 2), SYNTH 1 and SYNTH 2
  (AWM2 sample engine), DX (4-operator FM), SAMPLER (7 samples, one per Synth key).
- **Patterns**: each track has 3 patterns (expandable to 6), 1–128 steps long. One pattern per
  track plays at a time, all looping together.
- **Song mode**: up to 16 scenes (snapshots of which pattern each track plays), played in order.
- Track knob LED: yellow = pattern 1–3, cyan = pattern 4–6.

## 2. Power, battery, volume

| Do this | How |
|---|---|
| Power on / off | Hold PLAY 2 s (project auto-saves) |
| Play / stop | Press PLAY |
| Volume | VOL+ / VOL−, or hold one + turn ALL |
| Battery level | Hold ALL + PLAY → Global Meter (cyan = charging, white = on battery, red flash = fault) |
| Frozen unit | Hold PLAY + PROJECT (forced off, unsaved changes lost) |
| Auto power-off (30 min) on/off | Hold Drum key 9 while powering on (other times via the app) |

- Charge with a USB-PD supply, 5 V / 1.5 A or more. 3–5 h to full; 3–4 h of play. Usable while charging.
- Low battery: Global Meter flashes red for 2 s every 90 s. When off, top meter LED is red while charging and goes out when full.
- After unplugging USB, wait 6 s before plugging back in.
- Headphones in PHONES mute the speaker.

## 3. Projects, tempo, swing

| Do this | How |
|---|---|
| Switch project 1–8 | Hold PROJECT + Drum key 1–8 (current = yellow; stops playback) |
| Snapshot current project | Hold PROJECT + the yellow key |
| Restore snapshot | Hold PROJECT + the cyan key |
| Delete project | Hold PROJECT + DELETE + its Drum key (leaves one KICK step) |
| Tempo (5–300 BPM) | BPM+ / BPM−, or hold one + turn ALL |
| Reset tempo to project's saved value | Press BPM+ and BPM− together |
| Swing (±58 ticks on even steps) | Press SWING, or hold SWING + turn ALL |
| Reset swing to 0 | Hold DELETE + SWING |
| Metronome on/off | Hold ALL + BPM+ (meter white = on) |
| Launch Quantize (when queued switches land) | Hold PROJECT + turn ALL (default 16 steps) |

- One snapshot slot only. It is cleared by switching project or powering off. A snapshot is also taken automatically right after a project loads, so you can always get back to "as loaded".
- Factory state: projects 1–3 hold demos, 4–8 are near-empty.
- Back up projects (single or full backup) with the SEQTRAK app's Project/Sound Manager.

## 4. Patterns

| Do this | How |
|---|---|
| Change pattern now | Turn Track knob (ALL = every track) |
| Queue pattern for next Launch Quantize | Press + turn Track knob, or hold Track knob + Drum key 1–6 (ALL works too) |
| Change pattern now via key | Hold Track knob + double-tap Drum key 1–6 |
| Go from 3 to 6 patterns | Hold Track knob + press blue Drum key 4–6 |
| Back to 3 patterns | Hold Track knob + press Drum keys 4, 5, 6 together |
| Length 1 / 2 / 4 / 8 bars | Press BAR LENGTH (selected Synth or SAMPLER track) |
| Length in steps (1–128) | Hold BAR LENGTH + turn Track knob |
| Drum track length | Hold PAGE + turn Drum Track knob |
| Copy pattern | Hold Track knob (or ALL) + Drum key for 2 s (meter flashes white) |
| Paste pattern | Hold Track knob (or ALL) + PAGE + Drum key |
| Delete pattern | Hold DELETE + Track knob (ALL = every track) |

- Lengthening copies existing bars in (bar 2 ← 1, 3 ← 1, 4 ← 2, 5–8 ← 1–4) unless the new bar already has data.
- Shortening hides data rather than deleting it, so lengthening again brings it back.
- Copy/paste works between like track types: Drum→Drum (same type), Synth/DX↔Synth/DX,
  Synth-type Drum tracks↔Synth/DX, SAMPLER→SAMPLER. P-locks and Motion come along; effect settings only if the effect type matches.

## 5. Track select, mute, solo

| Do this | How |
|---|---|
| Select track / audition (stopped) | Press Track knob |
| Mute / unmute | Hold MUTE + Track knob (green LED) |
| Unmute all | Hold MUTE + ALL |
| Solo / unsolo | Hold SOLO + Track knob (cyan LED) |
| Mute mode (one-press mutes) | Hold ALL + MUTE; press Track knobs to mute; ALL unmutes all; MUTE exits |
| Copy steps of current track | Hold a Drum key 2 s (Synth/SAMPLER tracks must be in Step Input mode) |
| Paste steps | Hold PAGE + Drum key |

Solo beats mute; unsolo restores the previous mutes. Queued switching is off in Mute mode.

## 6. Drum tracks

| Do this | How |
|---|---|
| Toggle a step | Select Drum track, press Drum key |
| Next page (patterns > 16 steps) | Press PAGE, or hold PAGE + turn ALL (current page flashes cyan on the meter) |
| Micro timing (−60…+59 ticks; a step is 120) | Hold lit Drum key(s) + turn Track knob |
| Substep / ratchet | Hold lit Drum key 2 s, then pick: off, ×2, ×3 (8th triplet), ×3 (16th triplet), ×4 from the 5 keys lit in the other row |
| Probability (8 levels, wraps) | Hold lit Drum key(s) + press MUTE; meter shows level |
| Finger-drum on Synth keys | Hold Drum Track knob + Synth key (toggle), then REC to record |
| Change track type | Stopped: hold Drum Track knob + hold Drum key 9 (Drum), 10 (DrumKit) or 11 (Synth) for 5 s until purple. **Erases the track's sequence.** |

**Drum track types (OS 2):**
- **Drum** (default): one drum sound, programmed on the Drum keys.
- **DrumKit**: 7 drum sounds on the Synth keys, worked like the SAMPLER track (step input always on).
  Defaults: 1 kick, 2 snare, 3 clap, 4 closed hat, 5 open hat, 6 tom, 7 shaker/tambourine.
  Only the raw drum wave is used, so saved edits to a drum sound don't carry over.
- **Synth**: turns the track into an extra AWM2 synth track, operated like SYNTH 1/2.

## 7. Synth tracks (SYNTH 1, SYNTH 2, DX)

| Do this | How |
|---|---|
| Play live | Select track, press Synth keys |
| Record live (overdubs) | Press REC, play, REC again to stop |
| Quantize on/off while recording | Hold ALL + REC (default on, 1/16; finer options in app) |
| Octave (+2…−3) | OCTAVE, or hold OCTAVE + turn ALL |
| Scale (8 per project) | SCALE, or hold SCALE + turn ALL |
| Key (semitones) | KEY, or hold KEY + turn ALL |
| Mono / Poly / Chord | Sound Design page 1, turn SD knob 2 |
| Edit a chord | In CHORD: hold ALL + Synth key, toggle notes on Drum keys (up to 4) |
| Keyboard on Drum keys | Hold ALL + KEY (OCTAVE or blue keys shift range) |
| Step Input mode on/off | Hold PAGE + Synth Track knob (or SAMPLER knob) |
| Step input: enter step | Press Drum key; it uses the last note(s) you played |
| Step input: add/remove a note | Hold Drum key + Synth key |
| Step input: note length | Hold lit Drum key + turn ALL (one note of a chord: also hold its Synth key) |
| Step input: change a step's pitch | Hold the step + turn SD knob 2 (shows PITCH) |

Default scales: minor, major, minor pentatonic, major pentatonic, lydian, dorian, mixolydian,
phrygian (editable in the app). Octave, scale, key and chord changes don't alter recorded notes.
Recording a note at the same pitch as an existing one rewrites that note's length. Step Input
mode switches off at power-off.

## 8. SAMPLER

| Do this | How |
|---|---|
| Play / record samples | Select SAMPLER, Synth keys play the 7 samples; REC records |
| Sample (max 16 s) | Select SAMPLER, press target Synth key (flashes red), REC SAMPLE to start and stop |
| Cancel sampling | Hold DELETE + REC SAMPLE (restores previous sample) |
| Choose source | Hold REC SAMPLE 2 s + white Drum key: mic/AUDIO IN · USB audio · resample |
| Count-in on/off | Hold ALL + REC SAMPLE (shared with live-record count-in) |
| Input level meter | Hold REC SAMPLE + VOL+ (toggle) |
| Mute one sample | Hold MUTE + Synth key (green) |
| Delete one sample's pattern | Hold DELETE + Synth key |
| Step input | Hold PAGE + SAMPLER knob, pick Synth key, toggle Drum keys; length = hold step + turn ALL |

- A cable in AUDIO IN overrides the mic. Resampling records SEQTRAK's own output (metronome muted).
- Auto-normalize is on by default (switch in app).
- Your own samples via the app: WAV, 44.1 kHz, 16/24-bit, up to 16 s.
- Save new samples you care about: overwriting a Synth key's sample also removes the old one from the snapshot.

## 9. Sound design

| Do this | How |
|---|---|
| Change sound | Select track, SD page 1, turn SD knob 1 (SAMPLER: pick Synth key first) |
| Jump to category / favourites | Hold SD knob 1 (page 1) + Drum key 1–15 = category, 16 = FAVORITE |
| Next page | Press SOUND PAGE |
| Advanced pages 3–5 | Hold SOUND PAGE 2 s (again to leave) |
| Save edited sound | Hold ALL + press SD knob 1 (adds "_editNN", inserted after the original, auto-favourited) |
| Undo / redo tweaks | UNDO/REDO (not for sound or effect *selection*) |

**Sound Design pages** (knobs 1 · 2 · 3 · 4):

| Page | Drum / DrumKit | SYNTH 1/2, Synth-type drum | DX | SAMPLER |
|---|---|---|---|---|
| 1 | Sound · Pitch · Pan · Volume | Sound · Mono/Poly/Chord · Pan · Volume | same as Synth | Sound · Pitch · Pan · Volume |
| 2 | Attack · Decay · Filter · Resonance | Attack · Decay/Release · Filter · Resonance | same | same as Drum |
| 3 (adv) | Reverb send · Delay send · EQ high · EQ low | same | same | same |
| 4 (adv) | — | Portamento · Arp type · Arp gate · Arp speed | same as Synth | Start · End · Loop on/off · Loop length |
| 5 (adv) | — | — | FM algorithm · Mod amount · Mod freq · Mod feedback | Pitch-EG attack level · attack time · decay level · decay time |

The filter is a single LP-HP control: one way is low-pass, the other high-pass. Portamento works in mono only.
Not lockable: sound select, mono/poly/chord, arp type and speed, sample start/end/loop.

### Parameter Lock and Motion

| Do this | How |
|---|---|
| P-lock a step | Hold lit Drum key(s) + turn SD knobs 1–4 or slide FX LEVEL (step turns purple) |
| Motion record | Hold REC + turn SD knobs or slide touch sliders while playing |
| Clear locks/motion for one knob (whole pattern) | Hold DELETE + press that SD knob or FX knob |
| Clear lock on one step | Hold Drum key + DELETE + press the knob |
| Clear all locks on a step | Turn the step off |

P-lock and Motion write the same data, so recording Motion over a lock replaces it. P-locking
VOLUME changes that note's velocity.

## 10. Effects

**Signal flow:** per track, Single effect → LP-HP filter → 2-band EQ → sends (Reverb and Delay,
shared) → Master effect → HIGH PASS → REPEATER → compressor → 5-band EQ.

| Do this | How |
|---|---|
| Choose what FX controls | MASTER/SINGLE switch (SINGLE = selected track) |
| Change effect | Turn FX: 8 categories × 8 presets; category on the Index, preset no. on the meter |
| Effect amount | Slide FX LEVEL |
| Filter sweep / stutter on the whole mix | Page 1: slide HIGH PASS / REPEATER (off when you lift your finger) |
| Effect parameters 2 and 3 | Press FX PAGE, then slide HIGH PASS / REPEATER |
| Kill the current effect | CLEAR FX |

FX categories: FILTER, REVERB, DELAY, COMPRESSOR, DISTORTION, MODULATION, DUCKER, OTHER.
Track effect settings are stored with the sound, so changing sound changes them.

**Handy presets** (Master and Single share most): FILTER 1–4 LPF (none → high resonance),
5–8 HPF. DELAY 1 ¼, 2 ping-pong ¼, 3 dotted ⅛, 4 ⅛, 5 ping-pong ⅛, 6 1/16, 7–8 analog.
DISTORTION includes wave folder, amp sims, bit crusher (7), turntable noise (8). DUCKER 1–8 =
sidechain-style pumping. OTHER: 1 beat repeat, 2 talking mod, 3–4 rotary, 5 enhancer,
6 auto synth, 7 slice, 8 vinyl break.

## 11. Mixer mode

| Do this | How |
|---|---|
| Enter / exit | Hold ALL + VOL+ (Index shows MIXER) |
| Pick what Track knobs set | Press SD knob 1 pan · 2 volume · 3 reverb send · 4 delay send |
| Set per track | Turn Track knobs (LEDs and meter show value) |
| Whole project | Turn ALL: master pan / volume, or reverb / delay return |
| Reverb / delay type | With knob 3 or 4 picked, turn FX (8 presets each) |
| Reverb / delay parameters | Slide FX LEVEL; FX PAGE for parameters 2 and 3 |

Send reverbs: HD Room, R3 Room, R3 Hall, HD Hall, R3 Plate, HD Plate, SPX Stage, Rev-X Hall.
Send delays: same eight as the Delay presets above.

## 12. Song mode

| Do this | How |
|---|---|
| Song mode on | Hold ALL + PROJECT (Index shows SONG; stops playback) |
| Scene mode / exit | Hold ALL + PROJECT again toggles Scene mode; exit Song mode from Scene mode the same way |
| Select scene | Press Drum key (Song: starts after current scene ends · Scene: at Launch Quantize) |
| Add scene (max 16) | Press an unlit Drum key (copies the selected scene) |
| Play / stop | PLAY (Song: plays on from selected scene · Scene: loops it) |
| Loop one scene in Song mode | Double-tap its Drum key (purple/cyan alternate); press again to release |
| Set scene contents | Turn Track knobs / ALL; mute and solo are stored too |
| Scene length | Hold PAGE + turn ALL; fully left = AUTO (longest pattern) |
| Delete scene | Hold DELETE + red Drum key (not while it plays) |

Looping the whole song is an app setting (off by default).

## 13. App, connections, MIDI

- **App** (iOS, Android, Mac, Windows): deeper editing (LFOs, alternate groups such as open/closed hats, full FM), project and sound backup, extra content, visualizer, live tutorial.
- **Bluetooth pairing**: open Device Connection in the app, then hold ALL + SWING on SEQTRAK (waits 30 s). The same combo shows cyan if already paired. Wi-Fi (2.4 GHz) is set up from the app for content transfers. Windows: USB only.
- **Content mode**: ALL LEDs red while the app manages content; press ALL to leave if the connection drops.
- **USB-C**: charging, MIDI (host or device, powers devices up to 500 mA), 44.1 kHz/24-bit stereo audio in and out. Windows needs the Yamaha Steinberg USB Driver; Mac is class-compliant.
- **MIDI DIN**: only via the included converter cable; connect with both units off.
- **MIDI channels**: KICK–PERC 2 = 1–7 · SYNTH 1 = 8 · SYNTH 2 = 9 · DX = 10 · SAMPLER = 11.
- **External clock**: switching project mid-play stops at the bar and restarts on a 2-bar boundary when you press PLAY (auto mode in app). Hold PROJECT + PAGE toggles this bar-sync behaviour.
- MIDI Thru defaults: DIN off, USB on, Bluetooth on.

**Useful CCs** (on the track's channel): volume 7, pan 10, drum pitch 25, mono/poly/chord 26,
attack 73, decay/release 75, cutoff 74, resonance 71, reverb send 91, delay send 94, EQ high 20,
EQ low 21, portamento 5, arp type 27 / gate 28 / speed 29, FM 116–119, single FX params 107–109.
Mute 23 and solo 24 are receive-only.

## 14. Maintenance (power-on combos)

| Do this | Hold while powering on |
|---|---|
| Factory reset (restores demos) | SAMPLER knob + UNDO/REDO |
| Format USB flash drive | DX knob + UNDO/REDO |
| Firmware update from USB drive (file `8Z33OS_.PGM`) | KICK knob + BAR LENGTH |
| Auto power-off toggle | Drum key 9 |

Update firmware only when fully charged; the app can also update over USB or Bluetooth.

## 15. LED colour cheat

| Colour | Means |
|---|---|
| Yellow | Current project; patterns 1–3 |
| Cyan | Patterns 4–6; snapshot available; solo; charging; current page |
| Green | Muted track or sample; Mute mode |
| Purple | P-locked step; track type changed; looping scene |
| Red | Recording; deleted; error / low battery; content mode |
| White | Setting on (metronome, quantize, count-in); copied / saved |

---

## Data List essentials

### Sound counts

2,424 presets in total: Drum 855, Synth (AWM2) 1,077, DX (FM) 100, SAMPLER 392.
More can be added through the app (500 MB user wave space).

### Category jump keys

Hold SD knob 1 on page 1 and press the Drum key. Key 16 = FAVORITE (lit only if you have favourites).

| Key | Drum | Synth / DX | SAMPLER |
|---|---|---|---|
| 1 | Kick | Bass | Vocal Count |
| 2 | Snare | Synth Lead | Vocal Phrase / Chant |
| 3 | Rim | Piano | Singing Vocal |
| 4 | Clap | Keyboard | Robotic Vocal / Effect |
| 5 | Snap | Organ | Riser |
| 6 | Closed HiHat | Pad | Laser / Sci-Fi |
| 7 | Open HiHat | Strings | Impact |
| 8 | Shaker / Tambourine | Brass | Noise / Distorted |
| 9 | Ride | Woodwind | Ambient / Soundscape |
| 10 | Crash | Guitar | SFX |
| 11 | Tom | World | Scratch |
| 12 | Bell | Mallet | Nature / Animals |
| 13 | Conga / Bongo | Bell | Hit / Stab / Instrument |
| 14 | World | Rhythmic | Percussion |
| 15 | SFX | SFX | Recorded Sound |

Biggest categories: Drum kicks (112), world percussion (111), snares (102); Synth leads (152),
pads (149); SAMPLER percussion (71), sci-fi/laser (60), vocal phrases (51).
Search every sound by name in [seqtrak-sound-list.html](../seqtrak-sound-list.html).

### Arpeggiator types (SD page 4, knob 2)

Off · Up · Up 2 oct · Down · Down 2 oct · Random · Random 2 oct · Up/Down A (+2 oct) ·
Up/Down B (+2 oct) · Thumb Up (slap & pop) · Unison · Chord 1 · Chord 2 · As Played.

### Effect types

The hardware's 8×8 presets draw on a larger type list; the app can pick any type for Single and
Master slots. Families:

- **Reverb**: SPX Hall/Room/Stage, HD Hall/Room/Plate, Rev-X Hall/Room, R3 Hall/Room/Plate, Gated, Reverse, Early Reflection, Space Simulator.
- **Delay**: tempo mono/stereo/cross, control, L-R, L-C-R, analog retro/modern.
- **Filter**: control filter, VCM mini filter, LP-HP filter.
- **Compressor / ducker**: VCM 376, classic, multiband, uni comp down/up, parallel.
- **Distortion**: amp sims, US/British/jazz combos and stacks, comp distortion, lo-fi, noisy, turntable, bit crusher, wave folder.
- **Modulation**: choruses, flangers, phasers, auto pan, tremolo, wahs, ring mod, spiralizers, tech modulation.
- **Other**: rotary, dynamic filter, auto synth, isolator, slice, vinyl break, beat repeat, VCM EQ 501, presence, enhancer, stereo optimizer, talking mod, mini booster, damper resonance, pitch change, gate+comp+EQ.

### What each Sound Design control actually changes

- **Pan, Volume** act on the whole *track* (P-locked Volume = note velocity). On DrumKit and SAMPLER they act on the selected key's sample.
- **Attack, Decay, Filter, Sends, EQ** are saved with the *sound*, so changing sound resets them.
- **DrumKit / SAMPLER Pitch, Decay, EQ** are per *sample/key*.

---

*Sources: Yamaha SEQTRAK User Guide OS V2.00 (01/2026), Quick Operation Guide, Data List
OS V2.00. Summarised in our own words for personal reference; not affiliated with Yamaha.*
