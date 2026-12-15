[简体中文](features.md) | **English** · [Back to README](../README.en.md)

# Features & Guides

Every film runs through the same unified pipeline: local JSON as the source of truth, `sync.py` for Markdown review, `narrate.py` for timeline arrangement, and `build.py` for JianYing Pro draft generation. Modes and visual modules compose independently on top of that single flow.

## Composable Options Matrix

| Dimension | Choices | Notes |
|:--|:--|:--|
| **Story** | Agent writes it | Agent reviews contact sheets and transcripts, then structures a narrative arc |
| | Shooting script (`拍摄脚本.md`) | Plan chapters, shots, and narration hints before filming; cut to actual footage afterwards |
| | You describe it / Training template | Follow your spoken outline, or follow a running / cycling / strength training plan |
| **Voice** (`voice`) | `live` (default) | All speech comes from on-camera dialogue and location sound |
| | `record` | Write a narration script (`旁白稿.md`) and record voice-over, or align existing recordings |
| | `none` | Visuals, ambient audio, and BGM only (`"ambient": true` keeps non-speech location audio) |
| | `tts` (AI voice-over) | 🚧 Reserved placeholder — exits with code 2 and reports "not supported yet" |
| **Opening** (`opening.style`) | `fastcut` | Accelerating beat-cut intro rendered by `opening.py` with original music & title; BGM begins after it |
| | `none` (default) | Film starts directly on the first item (training intros use `none` and register as the first graphic clip) |
| | More opening styles | 🚧 Planned (placeholder) |
| **Segments** (mix freely per item) | `live` | Picture and speech from one clip; duration follows the spoken line (supports `"ambient": true`) |
| | `visual` | Speech-free visuals: **explicit** (`visuals` + `dur`) or **auto-picked** (`pool` + `pins`, avoids bad frames, paces by `rhythm`, snaps to beats) |
| | `line` | Available with `voice: record`: one voice-over sentence with visuals cut to match its duration |

## Feature Status

| Feature | Status | Details |
|---|---|---|
| First-draft story script & pre-shoot script | ✅ | Narrative arc (`hook / setup / turn / escalation / payoff`) or pre-shoot `拍摄脚本.md` |
| Story structure suggestions | ✅ | Agent proposes hooks, turns, and payoffs from footage; final direction stays yours |
| Local footage understanding & condensation | ✅ | Blur/exposure scoring + offline `faster-whisper` transcription + orientation & graphic clip flags |
| Sports / training vlog template (running / cycling / strength) | ✅ | Animated venue + plan + auto-trimmed GPX intro, top-of-frame `caption` track, dedicated workout cover |
| BGM selection, beat-sync & auto-ducking | ✅ | Matches mood/story, detects beats via `librosa`, snaps visual cuts to beats, ducks under speech |
| Speech subtitles | ✅ | Bottom semi-transparent subtitles for selected live lines & narration (auto-splits >16 chars) |
| ↳ Lyric subtitles over BGM-only shots | 🚧 | Planned: display song lyrics over speech-free BGM stretches |
| Top-of-frame `caption` track (`说明文字`) | ✅ | Dedicated upper text track for km/pace/sets or location callouts, synced after beat-sync |
| Transitions, effects, filters & intro/outro animations | ✅ | Catalog-validated (`assets/fx_catalog.json`), proposed at story beats and ticked in Markdown |
| PiP: GPX route telemetry overlay | ✅ | Top-right mini-map HUD + bottom elevation/waypoint bar with alpha channel (16:9 landscape only) |
| PiP: Split-screen & corner window (`pip`) | ✅ | Left/right/top/bottom split with custom focus framing, or corner window overlay |
| Fast-cut opening sequence (`opening.py`) | ✅ | Accelerating beat sheet + optional live hook + synthesized royalty-free music + title reveal |
| ↳ More opening styles | 🚧 | Planned (placeholder) |
| iPhone HDR → SDR detection & transcoding | ✅ | Flags 10-bit HLG / PQ during `probe.py`; `sdr.py` converts used clips so JianYing never hangs |
| Xiaohongshu (RedNote) covers & hashtags | ✅ | Vlog covers (`cover.py`), workout covers (`training.py --cover`), draft-card sync & 10 hashtags |
| AI voice-over (`voice: tts`) | 🚧 | Planned (placeholder only) |

---

## Feature Guides

### 1. Travel / Story Vlog & Pre-Shoot Shooting Script

- **Pre-shoot script**: Share your theme, trip duration, group size, gear, and director's intent. The agent creates `W/shoot_plan.json` and `拍摄脚本.md` with shot framing, estimated durations, tips, on-camera talking points (`kind: talk`), and `narr_hint` prompts (full narration lines are intentionally deferred until after you film).
- **Cut to what you filmed**: Run `sync.py` after returning to pull back your ticks and notes. The agent aligns real clips to planned shots — prioritizing what was actually captured, while harvesting unscripted surprises and candid dialogue as `live` segments.
- **Flexible composition**: Mix `live` speech, auto-picked `visual` pools (with must-have `pins`), and explicitly chosen `visuals`. Use `"reuse": true` for callbacks/flashbacks without copying source files, and `"mute": true` to silence windy or noisy underlying audio on specific shots.

### 2. Sports / Training Vlog Template (`training.py`)

Built for running, cycling, and strength workouts where crisp telemetry and pacing beat long voice-overs (see [`references/training.md`](../skills/vlog-autocut/references/training.md)):

- **No voice-over required**: Choose between `live` (keep breathing, pace callouts, partner chatter) or `none` (ambient + BGM). Explain workout progress via the top-of-frame `caption` track (`说明文字`), e.g. `Km 6 · 6'25"/km`, `Final 1 km · pick up to 4'30"`, or sets & weight.
- **Animated intro & GPX auto-trim**: Describe sport, title, date, venue, plan segments, and an optional background frame in `W/training.json`. `training.py` renders a 1080p or 4K intro: title & venue fade in → proportional workout bars highlight step by step → the GPX route draws in a single stroke. If you forgot to stop your watch, the trace is automatically trimmed to the planned total distance. Register it with `--register` as the first graphic clip; BGM starts right from the intro.
- **Local-only GPS privacy**: `training.py` draws pure local vector paths with zero map-tile downloads or reverse geocoding — your coordinates never leave your Mac.
- **Dedicated workout cover**: Run `training.py --work W --cover c005@4.5` to compose a 4:3 or 3:4 Xiaohongshu cover featuring date, venue, color-coded workout plan, and mini GPX trace, while automatically refreshing the JianYing draft card.

### 3. Fast-Cut Opening (`opening.py`)

With `"opening": {"style": "fastcut"}`, render a punchy 10–25 s opener right after writing the story (see [`references/opening.md`](../skills/vlog-autocut/references/opening.md)):

- **4 shot categories + optional live hook**: Picks full-speed clips (no slow-motion or freeze-frames) across scenery, genre highlight (e.g., tough trail terrain for hiking, first sizzle for food), story arc, and surprises. Optionally opens on a punchy live line timed down to word-level boundaries with matching subtitles.
- **Accelerating beat sheet**: Built around 120 BPM — stepping from 2 beats → 1 beat → ½ beat → ¼ beat with whip-pan transitions (`slideleft` / `slideright` / `smoothup` / `smoothdown`), `flash`, `impact`, and `rot+`/`rot-`, followed by a 1.5-beat black pause with reverse cymbal before landing the title on clean scenery. Vertical clips support custom `crop` heights for the 16:9 strip.
- **Synthesized royalty-free soundtrack**: Generates an original beat-locked score locally (Am–F–C–G kick, clap, accelerating snare, riser, reverse cymbal, hit, chimes; 4× oversampled limiting to `-16 LUFS`). After `--res 2160 --register`, `narrate.py` places it first and starts main BGM cleanly after the opening ends.

### 4. GPX Route Telemetry Overlay (`route.py`)

Designed for hikes, trail runs, and rides with a watch/app `.gpx` file (see [`references/route.md`](../skills/vlog-autocut/references/route.md)):

- **Dual alpha-channel overlays**: Run `route.py` after `narrate.py` and before `build.py` to render two 15 fps ProRes 4444 `.mov` tracks (`ov_card.mov` and `ov_bar.mov`): a top-right mini-map card (distance, cumulative climb, distance remaining, elapsed time, local clock) and a full-width bottom elevation & waypoint progress bar.
- **Timestamp-driven monotonic motion**: Maps each shot by capture time + in-point and rolls smoothly over 0.8 s across cuts. Flashbacks hold position rather than rewinding; mis-clocked clips can be pinned via `manual` or `final` in `route.json`. Validate with `--check` and `--preview KM`.
- **Multi-draft safety & subtitle clearance**: Pass `--tag v2` when creating a second draft from the same footage folder so earlier drafts keep their own overlay files. When `--route` is enabled in `build.py`, bottom subtitles automatically shift upward above the progress bar. **Note: 16:9 landscape projects only.**

### 5. Split-Screen & Corner Picture-in-Picture (`pip`)

Attach a `pip` object to any item in `narration_plan.json` (or write a `同框：` line in `剪辑确认.md`) to show two moments or angles together:

- **Split-screen (`layout: "split"`)**: Choose `side: left / right / top / bottom`. Both clips are cropped to half-frame and positioned cleanly (portrait footage is cropped to fit the cell). Tune framing with `main_focus` and `focus` (`0`–`1`, default `0.5`).
- **Corner window (`layout: "window"`)**: Main clip fills the canvas while the second clip overlays at `corner: tl / tr / bl / br` with `size` (`0.1`–`0.6`, default `0.3`).
- **Audio**: Secondary clip is muted by default; set `"audio": true` to keep its audio at 1.0. Written onto its own `同框` video track and verified in JianYing Pro 11.9.

### 6. Audio Mixing, Loudness, Beat-Sync & Auto-Ducking

- **Layered loudness targets**:
  - **Voice-over (`voice: record`)**: `normalize.py` runs two-pass FFmpeg `loudnorm` per recording into `-16 LUFS` / `-1.5 dBTP` WAV copies (originals untouched). `narrate.py` detects retakes and false starts, compresses pauses (`0.3`–`1.2 s`), and cuts visuals 0.3 s ahead of speech (J-cut).
  - **Live speech (`live`)**: Linearly gained to `-19 LUFS` (3 dB below narration for a natural on-location feel, true-peak capped at `-1 dBTP`). Volume gains above 100% are verified working in JianYing Pro 11.8+.
  - **Visual / ambient segments**: Set to `0.6` when BGM is present (`1.0` without BGM); underlying audio beneath voice-over ducks 18 LU below speech (capped at 15%).
- **Beat-sync (`beatsync.py`)**: `--analyze` computes BPM, beat timestamps, and relative energy sections via `librosa`. Marking `"beatsync": true` snaps visual-segment cuts to beats and segment endings to bar lines; downstream voice-over and subtitles shift smoothly without losing sync.
- **Auto-ducking**: BGM tracks are loudness-matched, ducked consistently under speech (maintaining ≥ 12 LU headroom for voice), and smoothly raised during speech-free gaps of ≥ 4 s. Use `"bgm": "drop"` for dramatic silence or `"bgm": "up"` on non-speech `live` segments.

### 7. Xiaohongshu Covers & Hashtags

- **Vlog covers (`cover.py`)**: Picks a clear hero frame (`c018@3.7` or external photo) plus 0–3 story-ordered thumbnails with optional single-character badges (the last badge gets a red stamp), title, subtitle, and tag. Automatically chooses 4:3 (`1440×1080`) for landscape cuts or 3:4 (`1242×1656`) for portrait/square cuts; point `--work` at a LUT-baked derived directory when grading externally.
- **Workout covers (`training.py --cover`)**: Pulls date, venue, workout plan, and mini GPX trace directly from `training.json`.
- **JianYing draft cover sync**: Cover generation automatically updates `draft_cover.jpg` for the latest draft (if JianYing is open, it warns you and lets you run `draft_cover.py` after quitting).
- **Hashtags**: Generates 10 copy-pasteable Xiaohongshu hashtags balanced across location (~3), theme/highlights (~3), format/community (2–3), and broad discovery (1).
