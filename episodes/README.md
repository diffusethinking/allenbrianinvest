# Episodes

```text
episodes/
  glossary.py          # shared ASR → subtitle corrections (use on every episode)
  GLOSSARY.md          # human docs + workflow
  epN/
    epN.mp4            # gitignored (large); keep locally
    epN.asr.srt        # Whisper output (gitignored; regenerate)
    epN.srt            # ship this — manual review complete
    fix_srt.py         # ep1 only today; optional per-episode overrides
```

## Episode 2 checklist

1. Create `episodes/ep2/` and add the MP4 (ignored by git).
2. Transcribe:
   ```bash
   .venv/bin/python scripts/transcribe.py episodes/ep2/*.mp4 -o episodes/ep2/ep2.asr.srt
   ```
3. Build a first-pass SRT:
   - **Option A:** Copy `ep2.asr.srt` → `ep2.srt`, run glossary mentally or a small script calling `apply_glossary()` on each cue.
   - **Option B:** Generalize `scripts/rebuild_srt_from_asr.py` for ep2 (today it is wired to ep1 paths).
4. Manual review `ep2.srt` in your editor.
5. Add new repeated mistakes to `glossary.py` and update `GLOSSARY.md` if needed.
6. Commit `ep2.srt` + glossary changes.

See root [README.md](../README.md) for ffmpeg / venv setup.