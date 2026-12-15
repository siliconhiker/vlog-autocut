[简体中文](workflow.md) | **English** · [Back to README](../README.en.md)

# Workflow & Inputs / Outputs

<p align="center">
  <img alt="vlog-autocut workflow: footage → inventory and scoring → the agent describes frames from contact sheets, local Whisper transcribes speech → the agent writes the story → arrangement and beat sync → confirm → build JianYing draft with subtitles" src="workflow.en.png" width="100%">
</p>

## Step-by-Step Pipeline

| Step | What happens | Outputs (under `<footage>/_autocut/` by default) |
|:--|:--|:--|
| **Pre-shoot**<br><sub>You · Agent</sub> | **The step that matters most: the more you shoot, the more stories you can tell.** Film the journey, scenery, conversations, and surprises. Optionally ask the agent for a shooting script before heading out (theme, chapters, shot list, talking points, and `narr_hint` narration prompts). Tick shots on your phone if you like; film off-script moments freely — the editor works from what you actually shot | Raw footage; `<footage>/拍摄脚本.md` (optional) |
| **0&nbsp;Set the tone**<br><sub>You</sub> | Weed out duplicates and failed takes first. Give the agent the footage folder, episode theme (a single word or short phrase), one-line background, favorite moments/surprises, voice mode (`live` / `record` / `none`), opening choice (`fastcut` / `none`), and BGM (named tracks or a local music library). For sports/training vlogs, also share venue, workout plan, and GPX | — |
| **1&nbsp;Inventory**<br><sub>`probe.py`</sub> | Scans duration, resolution, capture timestamps, silences, and flags iPhone HDR (10-bit HLG / PQ) clips; assigns stable `clip_id`s per file | `inventory.csv`, `silences.json` |
| **2&nbsp;Sample & score**<br><sub>`frames.py`</sub> | Extracts keyframes every 8 s plus scene-change keyframes, scores blur & exposure, and generates contact sheets and thumbnails | `frames.csv`, `contact/`, `thumbs/` |
| **3&nbsp;Understand footage**<br><sub>Agent · `transcribe.py` · `notes.py` · `orient.py`</sub> | Local `faster-whisper` transcribes speech offline at zero API cost; the agent reads contact sheets to write scene notes and marks upside-down clips, tilted frames, and graphic clips | `speech.json`, `scene_notes.json`, `footage_brief.md`, `orientation.json` |
| **4&nbsp;Write the story**<br><sub>Agent</sub> | Arranges the cut item by item (`live`, `visual`, `line`) following a narrative arc (`hook / setup / turn / escalation / payoff`), optionally proposing transitions, FX, filters, PiP, and top-of-frame `caption`s. With a shooting script, matches footage to planned shots while keeping strong off-script moments | `narration_plan.json` |
| **4.5&nbsp;Training intro**<br><sub>Agent · `training.py`</sub> | Sports/training vlogs (running / strength / cycling): renders an animated venue + training plan intro; if a GPX track is present, draws the route in one stroke (auto-trimmed to planned distance if you forgot to stop your watch) and registers it as the opening graphic clip | `<footage>/training/*_训练片头_*.mp4` |
| **4.5&nbsp;Fast-cut opening**<br><sub>Agent · `opening.py`</sub> | When `opening.style: fastcut` is chosen: picks scenery, genre highlights, story beats, and surprises into an accelerating beat sheet (optional live-sound hook → faster cuts → black beat → title) with synthesized royalty-free music, registered to play first | `<footage>/opening/*_快切开场_*.mp4` |
| **5&nbsp;Trial layout**<br><sub>`beatsync.py --analyze` · `narrate.py --dry-run` · `sync.py`</sub> | Analyzes song BPM & beats, selects clean shots avoiding bad frames, aligns cuts to beats, computes durations and unused clips, and generates a human-readable Markdown checklist | `bgm_analysis.json`, `narration_trial.json`, `<footage>/剪辑确认.md` |
| **6&nbsp;Polish**<br><sub>You · Agent · `sync.py`</sub> | Review and edit in `剪辑确认.md` or chat directly with the agent (adjust durations, swap shots, add must-have pins, toggle transitions/FX/PiP/captions). After Step 7 builds the draft, watch the rough cut in JianYing Pro and iterate as many rounds as needed | Round-tripped `narration_plan.json` |
| **7&nbsp;Build draft**<br><sub>`narrate.py` · optional `route.py` / `sdr.py` · `build.py` · `draft_cover.py`</sub> | Finalizes `shots.csv` and audio plan; optionally renders GPX telemetry overlays (`route.py`) and converts iPhone HDR clips to SDR (`sdr.py`); writes a native multi-track JianYing Pro draft, runs post-write verification, and sets the draft card cover | `shots.csv`, `narration_track.json`, JianYing draft folder (with `draft_cover.jpg`) |
| **7.5&nbsp;Cover**<br><sub>Agent · `cover.py` / `training.py --cover`</sub> | Optional: composes a Xiaohongshu (RedNote) cover — `cover.py` for vlogs (hero frame + title/subtitle + 0–3 badged thumbnails) or `training.py --cover` for workouts (date, venue, plan, and mini-route). Auto-selects 4:3 (landscape) or 3:4 (portrait) and updates the JianYing draft cover | `<footage>/封面/*.png` |
| **7.6&nbsp;Hashtags**<br><sub>Agent</sub> | Optional: proposes 10 tailored Xiaohongshu hashtags based on theme, location, story highlights, and format on a single copy-pasteable line | Returned in chat |
| **8&nbsp;Publish**<br><sub>You</sub> | Color grade, refine subtitles or text styling in JianYing Pro, and export to Xiaohongshu, Bilibili, or anywhere else | Final video |

> What a rough cut can become always starts with what was filmed: scripts select and pace footage cleanly, but they cannot invent unfilmed moments. Your creative leverage sits in two places — **Step 0 (setting the tone)** and **Step 6 (polishing)**.

## The Three Local Markdown Files

**Local files are the single source of truth.** Both `shoot_plan.json` and `narration_plan.json` live inside `<footage>/_autocut/`, and `sync.py` keeps human-friendly Markdown files in sync (placed at the top level of the footage folder by default, or anywhere you point `--md-dir`, such as an Obsidian vault or iCloud Drive folder).

Note that the on-disk Markdown filenames are fixed in Chinese so the scripts and skill share one convention:

1. **`拍摄脚本.md` (Shooting Script — editable)**: Generated before you film. Lists chapters, shot IDs (`**S01**`), framing, target duration, talking points, narration hints, tips, and a free-form `备注：` (note) line. Tick checkboxes and edit on your phone in any Markdown editor.
2. **`旁白稿.md` (Narration Script — read-only)**: Generated when `voice: record` is active. Lists sentences to record chapter by chapter with estimated durations and pause cues for live segments — read from it like a teleprompter (edit wording inside `剪辑确认.md`).
3. **`剪辑确认.md` (Edit Confirmation — editable)**: Generated after every trial layout. Displays each item's clip ID, original filename, scene description, thumbnail strip, duration, transitions/FX/filters, PiP, and top captions. `sync.py` reads your edits back with 3-way conflict detection, prints a diff summary, and flags unparseable lines rather than silently dropping them.

Below is an example from a fictional two-day hike (placeholder color blocks stand in for real frames; raw files live in [examples/](examples/)):

<table>
<tr>
<th width="33%"><code>拍摄脚本.md</code> (Shooting Script)<br><sub>Pre-shoot checklist; tick & jot notes on location</sub></th>
<th width="33%"><code>旁白稿.md</code> (Narration Script)<br><sub>Read-only teleprompter while recording voice-over</sub></th>
<th width="33%"><code>剪辑确认.md</code> (Edit Confirmation)<br><sub>Review thumbnails, edit timings/FX, tick to approve</sub></th>
</tr>
<tr>
<td valign="top"><a href="examples/拍摄脚本.md"><img src="examples/shoot.png" alt="Example 拍摄脚本.md (shooting script)"></a></td>
<td valign="top"><a href="examples/旁白稿.md"><img src="examples/narration.png" alt="Example 旁白稿.md (narration script)"></a></td>
<td valign="top"><a href="examples/剪辑确认.md"><img src="examples/edit.png" alt="Example 剪辑确认.md (edit confirmation)"></a></td>
</tr>
</table>

## Inputs & Outputs

### Inputs

- **Footage folder**: Recursively scans `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.mts`, `.m2ts`, `.mxf` (ignores macOS `._*` AppleDouble files).
- **Episode brief**: Theme, one-line background (helps both visual understanding and Whisper proper-noun accuracy), voice mode, and opening choice.
- **BGM (optional)**: Local `.mp3`, `.flac`, or `.m4a` tracks or a music folder (encrypted NetEase `.ncm` files are not supported).
- **Voice-over recordings (for `voice: record`)**: Supports both audio (`.m4a`, `.mp3`, `.wav`, `.aac`, `.flac`) and video files (`.mp4`, `.mov`, etc.), passed as a single file or a folder sorted by filename.
- **Shooting script (optional)**: Pre-shoot `shoot_plan.json` / `拍摄脚本.md` read back by `sync.py`.
- **GPX track (optional)**: A `.gpx` file exported from a watch or sports app placed in the footage folder — powers either the landscape **route telemetry HUD** (`route.py`) or the **sports/training animated intro & cover** (`training.py`).
- **Training plan info (for sports/training vlogs)**: Sport (`run` / `ride` / `strength`), title, date, venue, and workout segments (`km`, `pace`, `speed`, `detail`) in `training.json`.

### Outputs

Drafts are written to JianYing Pro's configured draft folder (default: `~/Movies/JianyingPro/User Data/Projects/com.lveditor.draft/<draft-name>/`):

| File | Contents |
|---|---|
| `draft_info.json` | Plaintext draft body stamped with your installed JianYing version; JianYing encrypts it automatically on first open |
| `draft_meta_info.json` | Draft metadata |
| `draft_cover.jpg` | JianYing home-screen card thumbnail (uses `<footage>/封面/` if a cover exists, otherwise picks the first non-black frame; refreshed automatically when covers are generated) |

#### Up to 9 Native JianYing Draft Tracks

| # | Track Name (in JianYing) | Type | Purpose |
|:--|:--|:--|:--|
| 1 | `主轨` (Main) | Video | Main timeline clips (with optional fast-cut opening or training intro placed first) |
| 2 | `同框` (PiP) | Video (optional) | Second clip for split-screen or corner picture-in-picture (`pip`) |
| 3 | `路标进度条` (Route Bar) | Video (optional) | Bottom elevation profile & waypoint progress bar (`route.py`, landscape only) |
| 4 | `轨迹小窗` (Route Card) | Video (optional) | Top-right mini-map + live distance, climb, and elapsed time HUD (`route.py`, landscape only) |
| 5 | `旁白` (Voice-Over) | Audio (optional) | Two-pass `loudnorm` voice-over WAV copies at `-16 LUFS` (`voice: record`) |
| 6 | `BGM` | Audio (optional) | Loudness-matched background music with beat-sync alignment and speech ducking keyframes |
| 7 | `字幕` (Subtitles) | Text (optional) | Bottom speech subtitles from live sound (`--subs`) or voice-over; auto-lifted above the route progress bar |
| 8 | `说明文字` (Captions) | Text (optional) | Top-of-frame `caption` track for km/pace/sets in training vlogs or location/context notes |
| 9 | `特效` (Effects) | Effect (optional) | Confirmed visual effects track (`fx_draft.py`; transitions, filters, and intro/outro animations attach directly to main-track clips) |

> **Zero-copy media**: Drafts reference source files by absolute path without duplicating gigabytes of video. Do not move or rename source clips after building, and keep derived assets inside `_autocut/derived/` (route overlays, HDR→SDR copies) and `_autocut/旁白_归一化/`.

All intermediate artifacts live inside `<footage>/_autocut/`, so every stage can be rerun independently. Rendered openings, training intros, and covers are saved to `<footage>/opening/`, `<footage>/training/`, and `<footage>/封面/`.

## Where This Is Heading

Today, `vlog-autocut` works as a three-layer partnership: **you** at the top (deciding what to shoot, filming, setting the tone, optionally recording narration, polishing, and publishing), an **AI coding agent** in the middle following a documented skill SOP, and **local Python/FFmpeg scripts** at the bottom handling deterministic media work and self-checks.

As coding agents become more capable at multi-modal reasoning and tool orchestration, the middle two layers will steadily merge — agents will orchestrate media inspection, story structuring, music selection, opening generation, trial layouts, draft building, and covers autonomously with far thinner SOPs and harness rules.

What will not change is the top row. Choosing what story deserves to be told, pointing the camera at real moments, and deciding what feels right remain the soul a creator puts into a film.
