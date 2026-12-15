[简体中文](cli-and-setup.md) | **English** · [Back to README](../README.en.md)

# Setup, Manual CLI & Repository Layout

## Environment Requirements

| Requirement | Notes |
|---|---|
| **macOS** | `pyJianYingDraft`'s encryption library only supports Windows; this tool writes plaintext drafts that JianYing Pro for macOS encrypts automatically on first open |
| **JianYing Pro 11.6+** (`VideoFusion-macOS`) | Reads `new_version` from `root_meta_info.json` and `app_version` from `Info.plist` on every run (tested through 11.9); no code changes needed after upgrades, though rerunning self-check is recommended |
| **Python ≥ 3.10 + [uv](https://docs.astral.sh/uv/)** | Every script declares PEP 723 inline dependencies that `uv run --script` installs automatically on first run — no manual virtualenv needed |
| **ffmpeg / ffprobe** | Recommended: `brew install ffmpeg` (requires `h264_videotoolbox`, `silencedetect`, `ebur128`, `loudnorm`, and `prores_ks`) |
| **~500 MB free disk space** | Default local Whisper `small` model downloaded on first transcription (configurable via `--model tiny / base / small / medium / large-v3`) |
| **Vision-capable Agent Skills coding agent** | Claude Code, Codex, Antigravity, etc. — reads contact sheets, plans the story, and orchestrates local scripts |

### Complete PEP 723 Python Dependencies

| Package | Used By | Purpose |
|---|---|---|
| `pymediainfo` | `probe.py`, `build.py` | Media metadata and stream inspection |
| `numpy` | `frames.py`, `beatsync.py`, `opening.py`, `training.py` | Frame scoring, audio synthesis, and video frame rendering |
| `pillow` | `frames.py`, `opening.py`, `training.py`, `route.py`, `cover.py` | Contact sheets, animated intros, route overlays, and cover layouts |
| `faster-whisper`, `socksio` | `transcribe.py` | Offline local speech transcription (`socksio` supports SOCKS proxies during model download) |
| `librosa`, `soundfile` | `beatsync.py` | BPM, beat timestamps, and energy-section analysis |
| `pyJianYingDraft` (pinned at `aoguai/pyJianYingDraft@69cee12`) | `build.py`, `fx_catalog.py` | JianYing Pro draft generation and effect catalog export |

---

## Installation & Migration

### 1. skills CLI (Recommended, Multi-Agent)

```bash
npx skills add siliconhiker/vlog-autocut -g -a claude-code    # Claude Code: ~/.claude/skills/
npx skills add siliconhiker/vlog-autocut -g -a codex          # Codex: ~/.codex/skills/
npx skills add siliconhiker/vlog-autocut -g -a antigravity    # Antigravity: ~/.gemini/antigravity/skills/
```

Update anytime with `npx skills update -g`. The skills CLI copies only `skills/vlog-autocut/` (instructions, scripts, catalog, vendored refs) without the promo videos or design docs in `docs/`.

### 2. Claude Code Plugin Marketplace (Claude Code Only)

```text
/plugin marketplace add siliconhiker/vlog-autocut
/plugin install vlog-autocut@vlog-autocut
```

Clones the repository and registers the skill with the plugin prefix (`vlog-autocut:vlog-autocut`).

### 3. `git clone` + Symlink (For Development)

```bash
git clone https://github.com/siliconhiker/vlog-autocut.git && cd vlog-autocut
mkdir -p ~/.claude/skills
ln -sfn "$PWD/skills/vlog-autocut" ~/.claude/skills/vlog-autocut
```

Replace `~/.claude/skills` with your agent's skills directory from Option 1. Local edits take effect immediately.

> **Migrating from `jianying-autocut`**: If you installed this skill under its former name, delete `~/.claude/skills/jianying-autocut` (or uninstall the old plugin) before reinstalling.

---

## Manual Step-by-Step CLI Pipeline

Commands below are listed in exact execution order. Set two shell variables first:

```bash
S=~/.claude/skills/vlog-autocut/scripts   # adjust to your agent's skills folder
W=~/Videos/my-trip/_autocut               # default work directory: <footage>/_autocut
```

### Phase 1: Inventory, Sampling, Transcription & Understanding

```bash
# 1. Inventory clips (duration, resolution, capture time, silences, HDR flag)
uv run --script $S/probe.py ~/Videos/my-trip

# 2. Extract keyframes, score blur/exposure, and build contact sheets (use --every 4 for denser sampling)
uv run --script $S/frames.py --work $W

# 3. Transcribe speech offline (--language defaults to zh; pass en or auto as needed; --model defaults to small)
uv run --script $S/transcribe.py --work $W --context "two-day hike" --language en

# [Optional · own voice-over] Transcribe narration files/folder (audio or video) and generate draft plan
uv run --script $S/transcribe.py --work $W --narration ~/Voice/my-trip/ --context "two-day hike" --language en
uv run --script $S/narrate.py --work $W --draft            # add --script $W/narration_script.json if you have a script

# After the agent reads $W/contact/ and writes $W/scene_notes.json, validate and build footage_brief.md
uv run --script $S/notes.py --work $W

# Record upside-down / unusable / tilted frames / graphic clips (run even with no flags to mark checked)
uv run --script $S/orient.py --work $W --flip c012 --bad c005@12 --graphic c023
```

### Phase 2: Story Plan, Optional Intro/Opening, Beat-Sync & Markdown Review

```bash
# The agent writes $W/narration_plan.json (schema in skills/vlog-autocut/references/narration.md)

# [Optional A · Fast-Cut Opening] After writing $W/opening_plan.json: validate → 1080p preview → 4K register
uv run --script $S/opening.py --work $W --check
uv run --script $S/opening.py --work $W
uv run --script $S/opening.py --work $W --res 2160 --register

# [Optional B · Training Intro] After writing $W/training.json: check → frame preview → 1080p → 4K register
uv run --script $S/training.py --work $W --check
uv run --script $S/training.py --work $W --preview 6
uv run --script $S/training.py --work $W
uv run --script $S/training.py --work $W --res 2160 --register

# [Optional · Beat-Synced BGM] Analyze beats for songs marked "beatsync": true in narration_plan.json
uv run --script $S/beatsync.py --work $W --song ~/Music/xxx.mp3 --analyze

# Trial layout (durations, selected shots, unused clips; add --pause-ratio 0.8 if voice-over feels rushed)
uv run --script $S/narrate.py --work $W --dry-run

# Generate / sync 剪辑确认.md (pass --md-dir for Obsidian/iCloud; rerun after editing to pull changes back)
uv run --script $S/sync.py --work $W

# Finalize shots.csv and narration_track.json once confirmed (pass --allow-unconfirmed to preview early)
uv run --script $S/narrate.py --work $W
```

### Phase 3: Pre-Build Derived Media (GPX / HDR), Draft Generation & Covers

```bash
# [Optional · GPX Route Overlay] Run AFTER narrate.py and BEFORE build.py (landscape only; use --tag v2 for extra drafts)
uv run --script $S/route.py --work $W --check
uv run --script $S/route.py --work $W --preview 8.5
uv run --script $S/route.py --work $W

# [Mandatory when iPhone HDR clips are used] Run BEFORE build.py to convert used HDR clips into SDR copies
uv run --script $S/sdr.py --work $W --check
uv run --script $S/sdr.py --work $W

# Fully quit JianYing Pro (⌘Q) first, then write the draft (add --replace to rebuild an existing draft)
uv run --script $S/build.py --work $W --name my-trip-rough-cut \
  --narration $W/narration_track.json \
  --subs $W/subtitles.json \
  --route $W/route_overlay.json

# [Optional · Xiaohongshu (RedNote) Covers] cover.py for vlogs; training.py --cover for workouts
uv run --script $S/cover.py --work $W --hero c018@3.7 --title 枸杞岛骑行 --sub 因祸得福 --tag Vlog --thumb c027@3.9:祸
uv run --script $S/training.py --work $W --cover c005@4.5

# [Optional] Refresh JianYing home-screen draft card cover manually (with JianYing quit)
uv run --script $S/draft_cover.py --work $W --name my-trip-rough-cut
```

---

## Repository Layout & All 24 Scripts

```text
skills/vlog-autocut/                Core skill package (installed by npx skills / plugin)
  SKILL.md                              Agent entry point & main SOP
  scripts/                              All 24 Python scripts (see table below)
  references/                           7 reference guides: story_plan.md · shoot_plan.md · narration.md · opening.md · training.md · route.md · pitfalls.md
  assets/                               Transitions / effects / filters / animations catalog (fx_catalog.json)
  vendor/video-script-refs/             Vendored video-script directing docs (MIT)
.claude-plugin/marketplace.json         Claude Code plugin manifest
docs/                                   Bilingual docs, workflow diagrams, Markdown samples, promo videos, specs & plans
tests/                                  27 pytest test files (./run_tests.sh)
```

### Complete Reference: All 24 Scripts in `skills/vlog-autocut/scripts/`

| Group | Script | Responsibility |
|:--|:--|:--|
| **Core Pipeline** | `probe.py` | Inventories duration, resolution, capture timestamps, silences & HDR flags → `inventory.csv`, `silences.json` |
| | `frames.py` | Extracts fixed-interval + scene-change keyframes, scores blur/exposure → `frames.csv`, `thumbs/`, `contact/` |
| | `transcribe.py` | Offline `faster-whisper` transcription for footage or narration (filters hallucinations, stores word timings) |
| | `notes.py` | Validates agent-written `scene_notes.json` and merges speech into `footage_brief.md` |
| | `orient.py` | Records upside-down (`--flip`), unusable (`--unusable`), bad frames (`--bad`), and graphic clips (`--graphic`) |
| | `beatsync.py` | Analyzes BGM BPM, beat grid, and energy sections via `librosa` (`--analyze`); retains legacy post-hoc sync |
| | `narrate.py` | Unified arranger: turns `narration_plan.json` into `shots.csv` and `narration_track.json` (dry-run, voice-over draft, auto-pick, beat-sync) |
| | `sync.py` | Bidirectional sync and 3-way conflict detection between JSON plans and `拍摄脚本.md` / `旁白稿.md` / `剪辑确认.md` |
| | `build.py` | Builds multi-track JianYing Pro drafts (version stamp, mixing, subs, captions, PiP, overlays, FX) and runs self-checks |
| **Optional Modules** | `opening.py` | Renders fast-cut openings (beat sheet, whip transitions, synthesized music, title) and registers them (`--register`) |
| | `training.py` | Renders animated sports/training intros (venue, plan, auto-trimmed GPX) and workout covers (`--cover`) |
| | `route.py` | Renders alpha-channel ProRes 4444 mini-map card and elevation/waypoint progress bar from GPX + `shots.csv` |
| | `sdr.py` | Detects and transcodes iPhone 10-bit HLG / PQ HDR clips used in the cut into 8-bit SDR copies |
| | `cover.py` | Composes 4:3 or 3:4 Xiaohongshu vlog covers (hero frame, title/sub/tag, 0–3 badged thumbnails) |
| | `draft_cover.py` | Generates or updates JianYing's home-screen card thumbnail (`draft_cover.jpg`) |
| **Internal, Audio & FX** | `common.py` | Shared constants, CSV/JSON helpers, local JianYing version detection, and split-screen crop math |
| | `loudness.py` | FFmpeg `ebur128` measurement, caching, and voice/BGM gain calculations (invoked by `build.py`) |
| | `normalize.py` | Two-pass FFmpeg `loudnorm` producing `-16 LUFS` WAV copies of voice-over recordings (invoked by `build.py`) |
| | `fx.py` | Parses and validates transitions, effects, filters, and intro/outro animations (no `pyJianYingDraft` dependency) |
| | `fx_catalog.py` | Exports `assets/fx_catalog.json` from `pyJianYingDraft` enums (rerun after library updates) |
| | `fx_draft.py` | Attaches validated FX to JianYing drafts and verifies them on read-back (invoked by `build.py`) |
| **Legacy Pipeline** | `story.py` | Legacy `story_plan.json` generator/validator (kept for backward compatibility; unused for new projects) |
| | `match.py` | Legacy shooting-script matcher to `story_plan.json` (unused for new projects) |
| | `plan.py` | Legacy shot planner CLI (its auto-selection and rhythm engine is reused internally by `narrate.py`) |

## Running Tests

The test suite contains **27 test files** (583 test functions / 664 parametrized pytest cases) covering arrangement, Markdown round-trip sync, loudness, beat-sync, PiP, training templates, covers, HDR transcoding, and bilingual workflow diagram parity:

```bash
./run_tests.sh
```
