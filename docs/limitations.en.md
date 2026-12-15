[简体中文](limitations.md) | **English** · [Back to README](../README.en.md)

# Limitations & Non-Goals

## JianYing Pro & Platform Constraints

- **macOS + JianYing Pro 11.6+ only (tested through 11.9)**: `pyJianYingDraft`'s encryption library only supports Windows, so this tool writes plaintext drafts that JianYing Pro for macOS encrypts on first open. Local version numbers are detected automatically on every run; **CapCut is untested**. Volume boosts above 100% are verified working in JianYing Pro 11.8+ (e.g., `volume: 1.88` displays as `+5.5 dB` in JianYing).
- **Encrypted drafts cannot be read back**: Once JianYing Pro opens a draft, it encrypts the project files. Manual edits made inside JianYing cannot be merged back, and rebuilding with `--replace` overwrites the entire draft directory. Save a duplicate in JianYing first if you want to preserve manual tweaks, or export the edited video and feed it back in as footage.
- **JianYing Pro must be completely quit (`⌘Q`) before writing**: Running `build.py` or `draft_cover.py` while JianYing is open risks having JianYing overwrite the draft on exit (the scripts refuse to proceed while the main app process is running).
- **Zero-copy absolute paths**: Drafts reference source clips and derived files (`_autocut/derived/`, `_autocut/旁白_归一化/`) by absolute path. Moving or renaming footage after building will break media links inside JianYing.
- **iPhone HDR footage (10-bit HLG / PQ) requires `sdr.py`**: Unconverted iPhone HDR clips cause JianYing Pro to hang when opening plaintext drafts (and read-back verification cannot catch this). `build.py` blocks until `sdr.py` converts used HDR clips to 8-bit H.264 SDR copies (slow — roughly 4× clip length for 4K — with minor color differences compared to original HDR).

## Vision, Audio & Editing Trade-Offs

- **Keyframe sampling granularity**: Contact sheets sample 1 frame every 8 seconds plus scene-change keyframes by default, so quick gestures or isolated tilted frames between samples can be missed. Use `frames.py --every 4` for fast-moving footage.
- **The agent cannot hear**: Speech relies on local `faster-whisper` transcription, which can mishear proper nouns or hallucinate in wind/silence (filtered via `no_speech_prob` and prompt-similarity heuristics, though visual double-checking is still wise). Loudness numbers come from FFmpeg `ebur128`, not subjective listening.
- **Only `live` segments protect speech**: Auto-picked `visual` segments do not check whether someone is talking; wrap meaningful dialogue in `live` segments so it is never cut mid-sentence.
- **Multi-camera clock sync**: Clips within a chapter are ordered roughly by capture time. Unsynchronized camera/phone clocks scramble chronological order and GPX alignment — fix timestamps beforehand (or pin clip times via `manual` in `route.json`).
- **Fragmented footage**: If a chapter consists solely of very short clips, rhythm smoothing cannot always avoid three short cuts in a row.
- **Voice-over sentence boundaries**: Whisper timing carries ~0.2–0.5 s tolerance. `narrate.py` only expands boundaries outward to silence (never trims inward), but occasional lines may still need start/end tweaks in `剪辑确认.md`.
- **Beat-sync only moves speech-free `visual` segments**: Spoken `line` and `live` durations stay intact. To land a chapter directly on a song's chorus, adjust the preceding visual segment's `dur` and rerun `--dry-run`.
- **BGM endings and looping**: Music always fades out at the end of the cut rather than re-editing the film to match the song's natural outro. If a track is shorter than its assigned span, it loops from its entry point with a warning and stops beat-syncing after the loop point (add a second song to maintain beat-sync).
- **GPX route overlay is 16:9 landscape only**: Vertical projects are not yet supported by `route.py`. When building a second draft from the same footage folder, pass `--tag` to `route.py` so existing drafts' overlay files are not overwritten.

## Local Markdown & Draft Scope

- **Three generated Markdown files**: Two are user-editable (`拍摄脚本.md` and `剪辑确认.md`), while `旁白稿.md` is **read-only** (edit narration wording in `剪辑确认.md`). Keep fixed IDs (`**S01**`, `**L03**`) and chapter anchors (`{#ch2}`) untouched, and place free-form notes after `备注：`. Syncing Markdown and `_autocut/thumbs/` to mobile (Obsidian, iCloud Drive, etc.) is managed by you.
- **No single-shot deletion inside auto-picked pools via Markdown**: To override an auto-picked visual segment, add a `必选` (must-have) pin in `剪辑确认.md` or ask the agent to convert that item to explicit `visuals`.
- **Shooting-script order vs. capture time**: Shot order in `拍摄脚本.md` structures the plan, while shots inside an auto-picked visual segment still largely follow chronological capture order.
- **No chapter title cards — top-of-frame `caption` track IS supported**: Chapter headings are kept inside Markdown for planning and are not burned into the timeline as title cards. However, **top-of-frame `caption` (`说明文字`) text is fully supported** — widely used in the sports/training template for km/pace/sets and optionally available in travel vlogs for contextual notes. Color grading is intentionally left to JianYing Pro.

## Explicit Non-Goals

Aligned with [`SKILL.md`](../skills/vlog-autocut/SKILL.md), the following are intentionally out of scope:

- **Automated export from JianYing Pro**: JianYing 7+ hides native export UI controls; export is done manually after polishing.
- **Reading back encrypted JianYing drafts**: Draft generation is strictly one-way.
- **AI voice-over / TTS (`voice: tts`)**: Reserved placeholder only, not implemented.
- **Slow-motion or freeze-frames to pad duration**: Never used to stretch short clips.
- **Web / cloud review artifact pages**: Local JSON + Markdown files are the single source of truth.
- **Automatic parallel montage / intercutting**.
- **Deleting unrelated footage automatically**: Users cull duplicate/unrelated files in Step 0.
- **Subtitle or caption text animations**: Clean base styling only; fancy text animations belong in JianYing Pro.
- **Online map basemaps or reverse geocoding**: `training.py` draws local vector paths only so GPS coordinates stay private.
- **Automatic audio denoising**: Handled inside JianYing Pro when wind or street noise needs cleanup.
