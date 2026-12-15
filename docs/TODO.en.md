[简体中文](TODO.md) | **English** · [Back to README](../README.en.md)

# TODO & Roadmap

## Planned

- End-to-end field check of the unified pipeline in JianYing Pro: handoff between fast-cut opening and BGM, beat-sync feel, and visual-segment ambient volume (`0.6`).
- **AI voice-over (`voice: tts`)**: Currently a reserved placeholder that exits with "not supported yet".
- **More opening styles**: Only `fastcut` and `none` exist today; expand with additional templates.
- **Lyric subtitles over BGM-only shots**: Display song lyrics over speech-free stretches backed only by music.
- **GPX route overlay (`route.py`)**: Add portrait/vertical layout support (currently 16:9 landscape only) and continue real-world testing in JianYing Pro.
- **Fine-grained shot removal in `剪辑确认.md`**: Allow dropping individual auto-picked shots directly from Markdown (currently requires adding a must-have pin or switching to explicit `visuals`).
- **Mobile Markdown round-trip check**: End-to-end phone editing pass for `拍摄脚本.md` read-back and multi-round `剪辑确认.md` sync.
- **Retire legacy CLI entry points**: Once several productions run cleanly on the unified pipeline, remove legacy entry points (`story.py`, `plan.py` CLI, `match.py`, and post-hoc `beatsync.py`).

## Known Trade-Offs & Polish Backlog

- **Best-effort speech preservation during beat-sync**: Looks within ±2 s for a beat that does not split speech, while chapter boundaries strictly snap to bar lines (in field tests on Gouqi Island, 5 of 7 spoken lines stayed completely intact; the other 2 were a 15 s sentence on a short clip and a line crossing a chapter boundary).
- **Whisper hallucination threshold**: Tuned on real outdoor footage (`no_speech_prob` 0.02–0.20 for real speech vs. 0.60 for hallucinations); dramatically different acoustic environments may warrant tuning.
- **HDR → SDR (`sdr.py`, shipped)**: Software 4K transcoding is slow; exploring hardware encoding acceleration while checking color parity inside JianYing Pro.
- **Split-screen & corner PiP (`pip`, shipped)**: Verified working in JianYing Pro 11.9; rounded corners and border styling for corner-window mode remain on the polish list.
