# SEQTRAK Resources: notes for Claude

This repo publishes two reference pages for the **Yamaha SEQTRAK** groovebox (OS V2.00) and is
also the user's workspace for asking how the SEQTRAK works. Answer questions using the panel's
own control names (see `docs/controls-layout.md`) and guide the user by where controls physically are.

- Live pages (GitHub Pages from `main`):
  - https://woodypianoshack.github.io/SEQTRAK_resources/seqtrak-cheatsheet.html
  - https://woodypianoshack.github.io/SEQTRAK_resources/seqtrak-sound-list.html
- Repo: https://github.com/woodypianoshack/SEQTRAK_resources (public)

## Layout

| Path | What it is | In git? |
|---|---|---|
| `seqtrak-cheatsheet.html` | Controls and button combos. **Hand-edited**, self-contained. | yes |
| `seqtrak-sound-list.html` | All 2,424 preset sounds. **Generated**: do not hand-edit. | yes |
| `src/seqtrak-sound-list.template.html` | Sound list markup, CSS, JS; `__SOUNDS__` marks where the tables go | yes |
| `data/sounds.json` | Sound list data (engines + one sound per line) | yes |
| `scripts/build_html.py` | Builds the sound list page from template + JSON (stdlib) | yes |
| `scripts/convert_docs.py` | Converts the Yamaha PDFs in `reference/yamaha-docs/` to Markdown | yes |
| `scripts/convert_web.py` | Converts saved web articles in `reference/web-articles/` to Markdown | yes |
| `scripts/requirements.txt` | Python deps for the two convert scripts only | yes |
| `docs/controls-layout.md` | Our own description of every control's location and name (not Yamaha text) | yes |
| `reference/yamaha-docs/` | Yamaha PDFs, the panel drawing PNG, and their `.md` conversions. Copyrighted, local only | **no** |
| `reference/web-articles/` | Yamaha blog articles (Blake's Take) as `.html` + `.md`. Copyrighted, local only | **no** |
| `README.md` | Public description of the pages | yes |

## Physical layout and terminology

Read `docs/controls-layout.md` before describing any operation. Key facts:

- Left end: [VOL+] [VOL−] [DELETE] [MUTE] [SOLO] [PAGE] [⏻/PLAY] (rear to front).
- Right end: [USB] [PHONES] [AUDIO IN] [MIDI] connectors, then [BPM+] [BPM−] [SWING] [PROJECT↑].
- Rear edge: [BAR LENGTH] [OCTAVE] [SCALE] [KEY] [REC SAMPLE] over the Synth section; [UNDO/REDO], [CLEAR FX].
- Front edge: Sound Design Page button, FX Page button.
- Drum keys 1–8 back row, 9–16 front row. Record key at back row column 9; Synth keys 1–3 back row, 4–7 front row.
- Sound Design knobs 1–4 run rear to front; knob 1 is printed SOUND.
- Some blog posts swap left/right for the end panels; the User Guide is right.

The source drawing is `reference/yamaha-docs/SEQTRAK LAYOUT.png` (Yamaha's, not committed).

## Answering questions about SEQTRAK functionality

Search the Markdown conversions, not the PDFs:

- `reference/yamaha-docs/SEQTRAK_user_guide_En_D0.md` (User Guide, OS V2.00, 109 pages, 01/2026): every
  operation. Chapters: 2 panel, 3 power, 4 projects, 5 tracks/patterns, 6 drum tracks (6.7 track types),
  7 synth tracks, 8 sampler, 9 sound design (page tables), 10 effects, 11 mixer, 12 mute mode,
  13 song mode, 14 app, 15 connections, 16 settings, 17 firmware, 18 specs/MIDI/effect presets.
- `reference/yamaha-docs/SEQTRAK_quick_operation_guide_En_B1.md` (26 pages): basics, charging, specs.
- `reference/yamaha-docs/SEQTRAK_data_list_En_D0.md` (Data List, OS V2.00, 163 pages): Track Type p.2,
  Sound List p.3–33, Wave List p.34, Arpeggio Presets p.59, Effect Block Diagram p.60, Effect Types p.61,
  Effect Parameters p.64, Effect Data Assign p.89, Effect Presets p.104, Sound Design Parameters p.108,
  MIDI Data Format p.111, MIDI Data Table p.117, MIDI Implementation Chart p.162.
- `reference/web-articles/blakes-take-seqtrak.md` and `blakes-take-seqtrak-os-v2-0.md`: Yamaha product
  specialist Blake Angelos's overview and OS 2.0 articles (app, connectivity, new track types,
  [ALL] knob shortcuts). Useful context; the User Guide wins on details.

Each PDF page starts with `<!-- page N -->`. For the User Guide N is the PDF page and the printed page
number is at the foot (`> SEQTRAK User Guide **N**`); they match. For the Data List, PDF page = printed page.
Use `grep -n -i`, read around the hit, and cite the guide and page.

**Pictures were not converted.** Many User Guide pages hold the key facts in diagrams (which Drum key does
what, LED colours, default scales, sampling-source keys, category jump grid). If an answer depends on a
figure, render the page and look at it:

```bash
.venv/bin/python -c "import pymupdf; pymupdf.open('reference/yamaha-docs/SEQTRAK_user_guide_En_D0.pdf')[PAGE-1].get_pixmap(dpi=90).save('/tmp/p.png')"
```

Facts already read from figures: default scales (UG p.48: Minor, Major, Minor Pentatonic, Major
Pentatonic, Lydian, Dorian, Mixolydian, Phrygian); octave range +2…−3 shown on the Global Meter;
category jump grid (UG p.37, in `docs/controls-layout.md`); substep keys ×1/×2/×3/×3/×4 (p.41);
track type keys 9/10/11 (p.45); sampling source keys MIC/AUDIO IN, USB, RESAMPLING (p.54);
keyboard input layout (p.50–51).

## Sound list data

`data/sounds.json`:

- `engines`: `[{key, title, sub}]` in page order: drum, synth, dx, sampler. `sub` is the line under
  the heading (raw HTML, so escape `&` as `&amp;`).
- `sounds`: `[engine, category, number, name]` (2,424). Drum 1–855, Synth 856–1932, DX 1933–2032 share
  one number range; Sampler 1–392 is separate. Rows of one category must stay together, in file order.
  Category order matters: the build labels the Nth category of each engine "key N", its category-jump
  Drum key (UG p.37), so keep categories in Data List order.

It was cross-checked against the Data List (Sound List, p.3–33) on 2026-12-19: every number, name and
category matches. The Data List itself has two typos (`Male Vocal- Whooh`, `Group Vocal- Ho ho uh uh`)
which the page spells with a space before the hyphen.

## Regenerating or modifying the pages

- **Cheatsheet**: edit `seqtrak-cheatsheet.html` directly. Function rows are `<tr><th scope="row">…</th><td>…</td></tr>`
  inside a `.card`; controls are `<kbd>`. A new card needs an `id="fn-…"` and a link in the `.bar` nav.
  Check every combo against the User Guide and cite nothing Yamaha wrote verbatim beyond control names.
- **Sound list**: edit `src/seqtrak-sound-list.template.html` and/or `data/sounds.json`, then
  `python3 scripts/build_html.py` (`--check` reports whether the page is current).
- Preview by opening the HTML file in a browser. Check light and dark mode, the filter box, and the nav links.
- Update `README.md` if counts or pages change.
- **Ask the user before committing or pushing**: pushing to `main` updates the public pages.

## Re-converting sources

```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/convert_docs.py        # PDFs -> .md (or pass specific PDFs)
curl -sL -A "Mozilla/5.0" -o reference/web-articles/<slug>.html <article url>
.venv/bin/python scripts/convert_web.py         # saved yamahasynth.com articles -> .md
```

Update the file names quoted above if Yamaha publishes new editions.

## Conventions

- Never commit anything from `reference/` (Yamaha copyright; the repo is public). `docs/` holds only our own writing.
- Pages say: unofficial fan reference, not affiliated with Yamaha. Keep the disclaimer in README.
- Keep both pages self-contained single files (only Google Fonts loaded externally).

## Privacy

- Never write the owner's real name, contact details or health details into any file, commit message or
  git author; say "the user" or "the owner". Commits use the anonymous GitHub noreply identity set in this
  repo's git config. The git history was restarted from one clean commit on 2026-12-20.
