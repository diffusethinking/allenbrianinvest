# allenbrianinvest

youtube channel: https://www.youtube.com/@AllenBrianInvest

## Transcribe episodes (local)

Requires [ffmpeg](https://ffmpeg.org/) (`brew install ffmpeg`) and Python deps:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-transcribe.txt
.venv/bin/python scripts/transcribe.py episodes/ep1/*.mp4 -o episodes/ep1/ep1.asr.srt
```

The first run downloads the Whisper weights (~3 GB for `large-v3`). On **Apple Silicon**, `--device auto` uses **MPS** (Metal) with `float16`. `condition_on_previous_text` defaults to **off** to reduce repetition hallucinations.

Output is `ep1.asr.srt` (~20 min CPU for a 24 min episode with `large-v3`). Rebuild subtitles (ASR intro + legacy tail; skips Whisper hallucination loops):

```bash
python3 scripts/rebuild_srt_from_asr.py
```

Backup of the prior `ep1.srt` is saved as `episodes/ep1/ep1.srt.bak`.

Rebuild uses **CPU ASR for the first ~2 minutes** (`ep1.asr.cpu.srt`, longer cues) and **MPS ASR for the rest** (`ep1.asr.srt`). Keep both files after transcribing.

Post-Whisper and manual-review replacements live in [`episodes/glossary.py`](episodes/glossary.py) — see [`episodes/GLOSSARY.md`](episodes/GLOSSARY.md).


