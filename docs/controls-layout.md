# SEQTRAK controls layout

Where every button, knob, key, slider, LED and connector sits on the Yamaha SEQTRAK (OS V2.00),
and what each is called. Use these names when describing operations, so they match the
Yamaha manuals and the on-panel printing.

Written from a study of the panel drawing in the User Guide, cross-checked against the User
Guide's "Panel Sections and Main Functions" chapter, the Quick Operation Guide and the
operation chapters. Page numbers are printed User Guide pages (UG) and Quick Operation Guide
pages (QOG). This is an unofficial description, not Yamaha text.

## Orientation

The unit is a long, flat bar (343 × 97 × 38 mm, 0.5 kg). Place it on a table with the printed
YAMAHA tab furthest from you. Then:

- **Top surface**: all knobs, keys, sliders, the Index, the Global Meter and the speaker grille.
- **Rear edge** (away from you): seven small buttons, five over the Synth section and two over
  the Sound Design & FX section.
- **Front edge** (towards you): two small buttons, the Sound Design Page button and the FX Page button.
- **Left end**: seven side buttons (volume, DELETE, MUTE, SOLO, PAGE, power/PLAY).
- **Right end**: four connectors and four side buttons (BPM, SWING, PROJECT).

Side and edge buttons are on the vertical faces, so you press them sideways. Their names are
printed on the top surface beside them. In panel drawings, "top of the drawing" is the rear edge.

> Some third-party write-ups (including one Yamaha blog article) swap "left" and "right" for the
> end panels. The User Guide is the authority: the volume/transport buttons are on the **left**
> end and the connectors are on the **right** end.

The top surface is split into three sections, left to right (UG p.11–12):

1. **Drum section**: [ALL] knob, seven Drum Track knobs, sixteen Drum keys.
2. **Synth section**: four Synth Track knobs, Record key, seven Synth keys, plus the five rear-edge
   buttons above it.
3. **Sound Design & FX section**: Index, Global Meter, Sound Design knobs, [FX] knob,
   [MASTER/SINGLE] switch, three touch sliders, speaker and microphone.

## Overview diagram

Top view, rear edge at the top. `( )` = knob, `[ ]` = key or button, `o` = LED,
`| |` = touch slider. Not to scale.

```
            rear-edge buttons:  BAR LENGTH  OCTAVE  SCALE  KEY  REC SAMPLE     UNDO/REDO   CLEAR FX
          +---------------------------------------+----------------------+-------+--+---------+---------+-----------------+
 VOL+  -> |  (ALL)o   (KICK)o  (SNARE)o  (CLAP)o  | (SYNTH 1)o (SYNTH 2)o| SOUND |o | (SD 1)  |  (FX)   | speaker / MIC   |
 VOL-  -> |                                       |                      | PITCH |o |         |         |                 |
 DELETE-> |  (HAT 1)o (HAT 2)o (PERC 1)o (PERC 2)o| (DX)o      (SAMPLER)o| ...   |o | (SD 2)  | MASTER/ |                 |
 MUTE  -> |                                       |                      | Index |o |         | SINGLE  +-----------------+
 SOLO  -> +---------------------------------------+----------------------+ (20   |o | (SD 3)  | |FX   | | |HIGH | |REPEAT|| <- BPM+
 PAGE  -> | [1 ][2 ][3 ][4 ][5 ][6 ][7 ][8 ]      | [REC][S1 ][S2 ][S3 ] | names)|o |         | |LEVEL| | |PASS | |ER    || <- BPM-
 PLAY  -> | [9 ][10][11][12][13][14][15][16]      | [S4 ][S5 ][S6 ][S7 ] |       |o | (SD 4)  | |     | | |     | |      || <- SWING
          |   Drum keys 1-16                      | Record key + Synth   |       |o |         | |     | | |     | |      || <- PROJECT↑
          +---------------------------------------+----------------------+-------+--+---------+---------+-----------------+
                                                       front-edge buttons:        Sound Design  FX Page
                                                                                  Page (•••)    (⠿)
 left end (side buttons)                                                    right end, rear to front: USB, PHONES,
                                                                            AUDIO IN, MIDI, then BPM+, BPM−, SWING, PROJECT↑
```

## Left end (UG p.14–15, items ①–⑥)

Seven buttons on the left end face, listed from the rear corner to the front corner.

| Order | Control | Main job |
|---|---|---|
| 1 | **[VOL+]** | Master volume up (speaker and [PHONES]). Hold and turn [ALL] for fast changes. |
| 2 | **[VOL−]** | Master volume down. |
| 3 | **[DELETE]** | Modifier for deleting patterns, projects, Parameter Locks, Motions, scenes, sample patterns; resets swing. |
| 4 | **[MUTE]** | Hold + press a Track knob to mute. Also lowers step probability (hold a lit Drum key + press [MUTE]). |
| 5 | **[SOLO]** | Hold + press a Track knob to solo. |
| 6 | **[PAGE]** | Switches 16-step pages on the Drum keys; modifier for Step Input mode, paste and drum pattern length. |
| 7 | **[⏻/PLAY]** | Press = play/stop. Hold 2 s = power on/off. Nearest the front-left corner. |

The power symbol is printed before "PLAY"; the manuals write it as [⏻/PLAY] (the PDF text layer
shows it as [ /PLAY] or [P/PLAY]).

## Top surface, Drum and Synth sections (UG p.15, items ⑦–⑪)

### Knobs (two rows of six)

All twelve knobs turn endlessly and also press down (push switch). Each has a column of **three
LEDs** on its right. These show the selected pattern: one LED per pattern slot. Yellow means
patterns 1–3, cyan blue means patterns 4–6 (UG p.29, 33). In Mixer mode the same LEDs show the
mix value.

| Row | Drum section (left block) | Synth section (right block) |
|---|---|---|
| Back row | **[ALL]**, **[KICK]**, **[SNARE]**, **[CLAP]** | **[SYNTH 1]**, **[SYNTH 2]** |
| Front row | **[HAT 1]**, **[HAT 2]**, **[PERC 1]**, **[PERC 2]** | **[DX]**, **[SAMPLER]** |

- **[ALL] knob** (back-left corner): changes the pattern on all 11 tracks at once. It is also the
  main modifier for combos (metronome, Mixer mode, Song mode, battery check, save sound, and so on).
- **Track knobs** (the other eleven): turn = change that track's pattern; press = select the track
  (and audition it when stopped). The seven drum ones are the "Drum Track knobs", the four synth
  ones the "Synth Track knobs" (strictly, [SAMPLER] is the SAMPLER track, not a Synth track).

Track names are printed in italics under (back row) or over (front row) each knob.

### Key grid (two rows of twelve keys)

Below the knobs is a 2 × 12 grid of keys, each with a bar-shaped LED that lights in several colours.

- **Drum keys** (left 8 columns, 16 keys): numbered **1–8 along the back row, 9–16 along the front
  row**, left to right. A pattern page plays from key 1 to key 16 (QOG p.13). "The lower left Drum
  key" in the manuals is key 9.
- **Record key** (column 9, back row): the only key with a dot printed on it instead of a bar.
  Real-time recording and Motion Recording; flashes red while recording.
- **Synth keys** (columns 10–12 back row, and 9–12 front row, 7 keys): numbered **1–3 along the back
  row** (right of the Record key) and **4–7 along the front row** (UG p.44). They play the selected
  Synth, SAMPLER or DrumKit track; on the SAMPLER track each key holds one sample.

Drum keys double as selectors in many functions:

| Use | Keys |
|---|---|
| Select project 1–8 (hold [PROJECT↑]) | Drum keys 1–8 |
| Select pattern 1–6 (hold a Track knob) | Drum keys 1–6 |
| Track type (hold a Drum Track knob) | 9 = Drum, 10 = DrumKit, 11 = Synth |
| Song mode scenes 1–16 | Drum keys 1–16 |
| Sound category jump (hold Sound Design knob 1) | 1–15 = categories, 16 = FAVORITE (see below) |
| Substep choice (hold a lit Drum key 2 s) | five keys in the other row: ×1, ×2, ×3 (8th triplet), ×3 (16th triplet), ×4 |
| Sampling source (hold [REC SAMPLE] 2 s) | three white keys: MIC/AUDIO IN, USB, RESAMPLING |
| Auto Power Off toggle | hold key 9 while powering on |
| Keyboard Input mode | front row = white notes C D E F G A B C, back row = black notes C# D# _ F# G# A#; back-row keys 1 and 8 (blue) shift the range |

Sound category jump order (UG p.37):

| Drum key | Drum tracks | Synth tracks (SYNTH 1, SYNTH 2, DX) | SAMPLER track |
|---|---|---|---|
| 1 | Kick | Bass | Vocal Count |
| 2 | Snare | Synth Lead | Vocal Phrase / Chant |
| 3 | Rim | Piano | Singing Vocal |
| 4 | Clap | Keyboard | Robotic Vocal / Effect |
| 5 | Snap | Organ | Riser |
| 6 | Closed HiHat | Pad | Laser / Sci-Fi |
| 7 | Open HiHat | Strings | Impact |
| 8 | Shaker / Tambourine | Brass | Noise / Distorted Sound |
| 9 | Ride | Woodwind | Ambient / Soundscape |
| 10 | Crash | Guitar | SFX |
| 11 | Tom | World | Scratch |
| 12 | Bell | Mallet | Nature / Animals |
| 13 | Conga / Bongo | Bell | Hit / Stab / Musical Instrument Sound |
| 14 | World | Rhythmic | Percussion |
| 15 | SFX | SFX | Recorded Sound |
| 16 | FAVORITE | FAVORITE | FAVORITE |

DrumKit track default sounds per Synth key (UG p.44): 1 Kick, 2 Snare, 3 Clap, 4 Closed HiHat,
5 Open HiHat, 6 Tom, 7 Shaker/Tambourine.

## Rear edge (UG p.15–16, items ⑫–⑯, ⑲, ㉒)

Seven buttons on the rear face, left to right. Their labels are printed along the rear border of
the top surface.

| Position | Control | Main job |
|---|---|---|
| Over the Synth section, 1 | **[BAR LENGTH]** | Pattern length 1/2/4/8 bars; hold + turn a Track knob for 1–128 steps. From OS V2.00 it works on Drum tracks too. |
| 2 | **[OCTAVE]** | Synth key octave (+2 to −3). |
| 3 | **[SCALE]** | Synth key scale (8 per project). |
| 4 | **[KEY]** | Synth key transpose in half steps. |
| 5 | **[REC SAMPLE]** | Start/stop sampling on the SAMPLER track; hold 2 s to choose the source. |
| Over the Sound Design knobs | **[UNDO/REDO]** | Undo/redo sound and effect parameter changes. |
| Over the [FX] knob | **[CLEAR FX]** | Drop the selected effect parameter to its minimum. |

## Top surface, Sound Design & FX section (UG p.16–17, items ⑰–㉗)

Left to right:

1. **Index** (⑰): a printed column of 20 names that light up to show the selected parameter, effect
   category or mode. Top to bottom: SOUND, PITCH, MONO/POLY, CHORD, PAN, VOLUME, ATTACK, DECAY,
   MICROTIMING, FILTER, RESONANCE, REVERB, DELAY, COMP, DISTORTION, MODULATION, DUCKER, OTHER,
   MIXER, SONG. FILTER, REVERB, DELAY, COMP, DISTORTION, MODULATION, DUCKER and OTHER double as the
   eight effect categories when you turn [FX]. MIXER and SONG light in those modes.
2. **Global Meter** (⑱): a vertical column of **8 LEDs** beside the Index. Shows a value (level,
   tempo, probability, preset number 1–8, number of bars, battery level) or a status flash
   (white = saved/copied, red = error or low battery).
3. **Sound Design knobs 1–4** (⑳): a vertical column of four push knobs, numbered 1 at the rear to
   4 at the front. Knob 1 is printed **SOUND** (it selects the sound on page 1). Each has a small
   three-dot mark to its right.
4. **[FX] knob** (㉓): push knob at the top of the next column; turn to choose effect type
   (8 categories × 8 presets) or, in Mixer mode, the reverb/delay preset.
5. **[MASTER/SINGLE] switch** (㉔): small slide switch under [FX]. MASTER = master effect on the whole
   mix; SINGLE = the selected track's own effect.
6. **Touch sliders** (㉕): three vertical strips, each marked with eight horizontal bars. Left to right:
   **[FX LEVEL]** (under the switch), **[HIGH PASS]**, **[REPEATER]** (both under the speaker).
   HIGH PASS and REPEATER on page 1 act on the whole mix and switch off when you lift your finger.
7. **Speaker and microphone** (㉗): grille at the back-right of the top surface; the **MIC** hole is
   marked in the grille's back-right corner.

Touch slider pages (UG p.73–77):

| FX page | [FX LEVEL] | [HIGH PASS] | [REPEATER] |
|---|---|---|---|
| 1 | Effect parameter 1 | High-pass filter cutoff (whole mix) | Beat repeat length (whole mix) |
| 2 | Effect parameter 1 | Effect parameter 2 | Effect parameter 3 |

## Front edge (UG p.16–17, items ㉑, ㉖)

Two buttons on the front face, below the Sound Design & FX section. On the top surface they are
marked only by small dot icons at the front border.

| Position | Control | Marking | Main job |
|---|---|---|---|
| Below the Sound Design knobs | **Sound Design Page button** | `•••` | Cycle Sound Design pages; hold 2 s for the advanced pages. |
| Below [FX LEVEL] | **FX Page button** | `⠿` (six dots) | Toggle touch slider page 1/2. |

The same six-dot icon is printed under [HIGH PASS] and [REPEATER], but there is no button below those.

## Right end (UG p.17–18, items ㉘–㉞)

Listed from the rear corner to the front corner.

| Order | Control | Type | Notes |
|---|---|---|---|
| 1 | **[USB]** | USB Type-C | Charging, audio interface (2 in / 2 out, 44.1 kHz/24-bit), USB MIDI host and device. Wait 6 s before reconnecting. |
| 2 | **[PHONES]** | 3.5 mm stereo mini jack | Headphones; mutes the speaker. |
| 3 | **[AUDIO IN]** | 3.5 mm stereo mini jack | Line input; becomes the sampling source when a cable is plugged in. |
| 4 | **[MIDI]** | Proprietary socket | 5-pin MIDI IN/OUT via the included converter cable only. Connect with the power off. |
| 5 | **[BPM+]** | Side button | Tempo up (5–300 BPM). |
| 6 | **[BPM−]** | Side button | Tempo down. Both together = back to the project's starting tempo. |
| 7 | **[SWING]** | Side button | Swing (−58 to +58 ticks). |
| 8 | **[PROJECT↑]** | Side button | Modifier for project select/delete/snapshot, Launch Quantize, Song mode. Nearest the front-right corner. |

## LED colour language

| Colour | Typical meaning |
|---|---|
| Yellow | Current project (Drum key); patterns 1–3 (Track knob LEDs) |
| Cyan blue | Patterns 4–6; temporarily saved project; soloed track; charging; current page on the Global Meter |
| Green | Muted track or muted sample; Mute mode (3 LEDs on [ALL]) |
| Purple | Step with a Parameter Lock; track type change done |
| Red | Recording (Record key flashes); pattern just deleted; scene to delete; low battery or error; content mode (3 LEDs on [ALL]) |
| White | Setting on (metronome, quantize, count-in, bar sync); save/copy confirmed (Global Meter flash) |
| Blue | Optional slots (Drum keys 4–6 when a track has only 3 patterns); range-shift keys in keyboard/chord edit |

## Terminology quick list

- **Track knob** / **Drum Track knob** / **Synth Track knob**, **[ALL] knob**: the twelve knobs.
- **Drum key 1–16**, **Synth key 1–7**, **Record key**: the 24-key grid.
- **Sound Design knob 1–4**, **Sound Design Page button**, **Sound Design Page 1–5** (3–5 are
  "advanced", reached by holding the page button 2 s).
- **[FX] knob**, **[MASTER/SINGLE] switch**, **touch sliders** ([FX LEVEL], [HIGH PASS], [REPEATER]),
  **FX Page button**.
- **Index** (lit parameter names), **Global Meter** (8-LED column).
- **Hold** = keep pressed while doing the next action; **press and turn** = push a knob down while
  turning it (coarse steps, usually one bar = 16 steps).
