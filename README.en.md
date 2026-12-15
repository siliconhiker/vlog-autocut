<h1 align="center">vlog-autocut</h1>

<p align="center"><a href="README.md">简体中文</a> | <b>English</b></p>

<p align="center">
  <b>Turn a folder of travel, outdoor, or sports/training (running, cycling, fitness) footage into a story-ordered, multi-track rough-cut draft that JianYing Pro 11.6+ (macOS, tested through 11.9) opens directly.</b><br>
  Your coding agent understands visuals and speech locally, writes a story or matches your shooting script, and builds subtitles, voice-over, beat-synced BGM, PiP, and openings — all you do is polish and export.
</p>

<p align="center">
  <img alt="macOS" src="https://img.shields.io/badge/macOS-only-111111?style=flat-square&logo=apple&logoColor=white">
  <img alt="JianYing Pro 11.6+" src="https://img.shields.io/badge/JianYing%20Pro-11.6%2B-081431?style=flat-square">
  <a href="https://www.python.org/"><img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white"></a>
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Antigravity-bf4520?style=flat-square">
  <a href="https://github.com/siliconhiker/vlog-autocut/actions/workflows/test.yml"><img alt="test" src="https://img.shields.io/github/actions/workflow/status/siliconhiker/vlog-autocut/test.yml?branch=main&style=flat-square&label=test"></a>
  <a href="./LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-1F6FEB?style=flat-square"></a>
  <a href="https://linux.do"><img alt="LINUX DO" src="https://img.shields.io/badge/LINUX-DO-FFB003.svg?style=flat-square&logo=data:image/svg%2bxml;base64,DQo8c3ZnIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgd2lkdGg9IjEwMCIgaGVpZ2h0PSIxMDAiPjxwYXRoIGQ9Ik00Ni44Mi0uMDU1aDYuMjVxMjMuOTY5IDIuMDYyIDM4IDIxLjQyNmM1LjI1OCA3LjY3NiA4LjIxNSAxNi4xNTYgOC44NzUgMjUuNDV2Ni4yNXEtMi4wNjQgMjMuOTY4LTIxLjQzIDM4LTExLjUxMiA3Ljg4NS0yNS40NDUgOC44NzRoLTYuMjVxLTIzLjk3LTIuMDY0LTM4LjAwNC0yMS40M1EuOTcxIDY3LjA1Ni0uMDU0IDUzLjE4di02LjQ3M0MxLjM2MiAzMC43ODEgOC41MDMgMTguMTQ4IDIxLjM3IDguODE3IDI5LjA0NyAzLjU2MiAzNy41MjcuNjA0IDQ2LjgyMS0uMDU2IiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZWNlY2VjO2ZpbGwtb3BhY2l0eToxIi8+PHBhdGggZD0iTTQ3LjI2NiAyLjk1N3EyMi41My0uNjUgMzcuNzc3IDE1LjczOGE0OS43IDQ5LjcgMCAwIDEgNi44NjcgMTAuMTU3cS00MS45NjQuMjIyLTgzLjkzIDAgOS43NS0xOC42MTYgMzAuMDI0LTI0LjM4N2E2MSA2MSAwIDAgMSA5LjI2Mi0xLjUwOCIgc3R5bGU9InN0cm9rZTpub25lO2ZpbGwtcnVsZTpldmVub2RkO2ZpbGw6IzE5MTkxOTtmaWxsLW9wYWNpdHk6MSIvPjxwYXRoIGQ9Ik03Ljk4IDcwLjkyNmMyNy45NzctLjAzNSA1NS45NTQgMCA4My45My4xMTNRODMuNDI2IDg3LjQ3MyA2Ni4xMyA5NC4wODZxLTE4LjgxIDYuNTQ0LTM2LjgzMi0xLjg5OC0xNC4yMDMtNy4wOS0yMS4zMTctMjEuMjYyIiBzdHlsZT0ic3Ryb2tlOm5vbmU7ZmlsbC1ydWxlOmV2ZW5vZGQ7ZmlsbDojZjlhZjAwO2ZpbGwtb3BhY2l0eToxIi8+PC9zdmc+"></a>
</p>

<p align="center"><a href="https://github.com/siliconhiker/vlog-autocut/raw/main/docs/promo-v2/promo.mp4"><img alt="Promo 2.0: one full production (click to play)" src="docs/promo-v2/poster.jpg" width="100%"></a></p>

<p align="center"><sub>2:44 promo (in Chinese): one trail-running vlog on Hangzhou's Biaoyi trail from pre-shoot to publish (faces blurred, author's narration, rendered locally with <a href="docs/promo-v2/">Remotion</a>).<br>
⬇ <a href="https://github.com/siliconhiker/vlog-autocut/raw/main/docs/promo-v2/promo.mp4">Download mp4</a></sub></p>

---

## Why vlog-autocut

- **Story-first directing & dual workflows**: Structures travel/outdoor vlogs with a narrative arc (`hook / setup / turn / escalation / payoff`) — let the agent write the story afterwards OR plan a pre-shoot `拍摄脚本.md` and cut to it — PLUS a dedicated **sports/training vlog template** (animated venue/plan/GPX intro, top-of-frame pace/set `caption` track, workout cover — no voice-over needed).
- **100% local privacy, zero extra API cost**: Raw video and audio never leave your Mac — local `faster-whisper` transcribes speech offline and your own vision-capable coding agent (Claude Code, Codex, Antigravity, etc.) reads local contact sheets. No third-party VLM APIs or cloud uploads.
- **Human-in-the-loop via plain local Markdown**: Plans live in local JSON with synced, phone-editable Markdown (`拍摄脚本.md`, `旁白稿.md`, and thumbnail-backed `剪辑确认.md`) — edit in Obsidian, iCloud, or any editor and sync back with 3-way conflict detection via `sync.py`.
- **Zero-copy native multi-track JianYing Pro drafts**: Up to 9 tracks — main video, split-screen/window PiP, GPX route HUD & elevation bar, loudness-normalized voice-over (`-16 LUFS`, retake detection, J-cuts), beat-synced & auto-ducked BGM, bottom subtitles, top captions, transitions/FX/filters, fast-cut openings with synthesized royalty-free music, and automatic iPhone HDR → SDR checks.
- **End-to-end from pre-shoot to publish**: Covers shooting script → rough cut → JianYing draft & home-card cover → Xiaohongshu (RedNote) 4:3 / 3:4 covers (`cover.py` / `training.py --cover`) and 10 tailored hashtags.

## How It Works

<p align="center">
  <img alt="vlog-autocut workflow: footage → inventory and scoring → the agent describes frames from contact sheets, local Whisper transcribes speech → the agent writes the story → arrangement and beat sync → confirm → build JianYing draft with subtitles" src="docs/workflow.en.png" width="100%">
</p>

1. **Before Shoot (optional)**: Ask the agent for a shooting script (`拍摄脚本.md`) with theme, shot list, talking points, and narration hints; tick shots and jot notes on your phone as you film.
2. **Understand & Story**: Local scripts inventory clips (`probe.py`), score frames (`frames.py`), and transcribe speech offline (`transcribe.py`); your agent reads contact sheets and arranges `narration_plan.json` (plus optional fast-cut opening or training intro).
3. **Review in Markdown & Beat-Sync**: Automatically avoids bad frames, analyzes song beats, runs a dry-run layout, and generates `剪辑确认.md` with thumbnails; iterate edits via `sync.py` until it feels right.
4. **JianYing Draft & Cover**: Builds a zero-copy multi-track JianYing Pro draft (with self-check, loudness mixing, optional GPX overlay & HDR→SDR conversion) and generates a Xiaohongshu cover and hashtags.

> See **[Workflow & I/O](docs/workflow.en.md)** for the full step table, Markdown screenshots, all 9 JianYing tracks, and future direction.

## Quick Start

**Prerequisites**: macOS · JianYing Pro 11.6+ (tested through 11.9) · Python ≥ 3.10 & [uv](https://docs.astral.sh/uv/) · `ffmpeg` (`brew install ffmpeg`) · any vision-capable Agent Skills coding agent (Claude Code, Codex, Antigravity, etc.).

**Install (pick one)**:

```bash
# 1. skills CLI (recommended; update later with `npx skills update -g`)
npx skills add siliconhiker/vlog-autocut -g -a claude-code    # Claude Code: ~/.claude/skills/
npx skills add siliconhiker/vlog-autocut -g -a codex          # Codex: ~/.codex/skills/
npx skills add siliconhiker/vlog-autocut -g -a antigravity    # Antigravity: ~/.gemini/antigravity/skills/
```

```text
# 2. Claude Code plugin marketplace (registers as vlog-autocut:vlog-autocut)
/plugin marketplace add siliconhiker/vlog-autocut
/plugin install vlog-autocut@vlog-autocut
```

```bash
# 3. git clone + symlink (for development; adjust target directory for your agent)
git clone https://github.com/siliconhiker/vlog-autocut.git && cd vlog-autocut
mkdir -p ~/.claude/skills && ln -sfn "$PWD/skills/vlog-autocut" ~/.claude/skills/vlog-autocut
```

> **Migration note**: Formerly `jianying-autocut` — if you installed under the old name, remove `~/.claude/skills/jianying-autocut` (or uninstall the old plugin) before installing again.

**Prompt your agent**:

```text
Cut ~/Videos/my-trip into a travel vlog with live sound only and a fast-cut opening. Background: a two-day hike. Use ~/Music/xxx.mp3 as BGM.
I'm going to Gouqi Island for two days next week. Write me a shooting script.
I'm back; the footage is in ~/Videos/gouqi. Cut it to the shooting script.
My voice-over is in ~/Voice/gouqi/ and the footage in ~/Videos/gouqi. Cut it to the voice-over, with ~/Music/xxx.mp3 as BGM.
Cut ~/Videos/run-10k into a running training vlog: 10K easy run (9 km @ 6'30 + 1 km @ 4'30) at Century Park, GPX is in the folder, no voice-over.
```

## Documentation

| Guide | Covers |
|---|---|
| **[Workflow & I/O](docs/workflow.en.md)** | Full pre-shoot to publish step table, 3 local Markdown samples, all 9 JianYing tracks, roadmap vision |
| **[Features & Guides](docs/features.en.md)** | Composable options matrix, feature status, travel & training workflows, fast-cut opening, GPX HUD, PiP, audio mixing & covers |
| **[Setup, Manual CLI & Layout](docs/cli-and-setup.en.md)** | All PEP 723 dependencies, install details, ordered manual CLI commands, all 24 scripts & tests |
| **[Limitations & Non-Goals](docs/limitations.en.md)** | JianYing encryption & platform boundaries, sampling/Whisper/beat-sync trade-offs, explicit non-goals |
| **[TODO & Roadmap](docs/TODO.en.md)** | Upcoming improvements and known trade-offs |

<sub>Note: Agent skill instructions under `skills/vlog-autocut/` are written in Chinese.</sub>

## Acknowledgements & License

- **[GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft)** & **[aoguai/pyJianYingDraft](https://github.com/aoguai/pyJianYingDraft)** (Apache-2.0, pinned commit `69cee12`): Python foundation for JianYing draft generation.
- **[zenstory-ai/video-recap-skills](https://github.com/zenstory-ai/video-recap-skills)** (MIT, © 2026 PiteChen): vendored `video-script` directing method docs ([`vendor/LICENSE-video-recap-skills`](skills/vlog-autocut/vendor/LICENSE-video-recap-skills)).
- **[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)** (MIT): design system used for the workflow diagrams.
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** (MIT) & **[FFmpeg](https://ffmpeg.org/)** (system install): local speech transcription, silence detection, and EBU R128 loudness analysis.
- Online tutorial 《剪映自动化粗剪 · 即抄提示词（适配剪映 11.6）》: source of lessons on version alignment and zero-copy footage paths.

Released under the [MIT](LICENSE) license; vendored files under `vendor/` retain their original MIT license.
