# allenbrianinvest

youtube channel: https://www.youtube.com/@AllenBrianInvest

## Transcribe episodes (local)

Requires [ffmpeg](https://ffmpeg.org/) (`brew install ffmpeg`) and Python deps:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-transcribe.txt
.venv/bin/python scripts/transcribe.py episodes/ep1/*.mp4 -o episodes/ep1/ep1.asr.srt
```

The first run downloads the Whisper weights (~3 GB for `large-v3`). On Apple Silicon, MPS is often faster: `--device mps --compute-type float16`.

Output is `ep1.asr.srt` (~20 min CPU for a 24 min episode with `large-v3`). Merge into `ep1.srt` manually or extend `episodes/ep1/fix_srt.py` (e.g. Alan → Allen, channel name).


