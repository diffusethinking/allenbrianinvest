# Subtitle glossary (Allen & Brian Invest)

**Source of truth after you finish editing:** `episodes/ep1/ep1.srt` (and later `ep2/ep2.srt`, …).

**For automation:** add recurring find/replace pairs to [`glossary.py`](glossary.py). They run on:

- `python3 scripts/rebuild_srt_from_asr.py` (post-Whisper)
- `episodes/ep1/fix_srt.py` → `fix_chinese()`

**Whisper bias:** [`glossary.WHISPER_INITIAL_PROMPT`](glossary.py) is used by `scripts/transcribe.py`.

## Workflow for episode N

1. Transcribe: `.venv/bin/python scripts/transcribe.py episodes/epN/*.mp4 -o episodes/epN/epN.asr.srt`
2. (Optional) CPU intro + MPS body for ep1-style hybrid — see `scripts/rebuild_srt_from_asr.py`
3. **Manual pass** on `epN.srt` in an SRT editor
4. Copy new fixes into `glossary.py` (longest phrases first helps)
5. Do **not** run rebuild on a manually finished file unless you have a backup

## Learned from ep1 (84 line edits)

| Theme | Examples |
|--------|-----------|
| Names | Alan→Allen, Ben Cohen→**Ben Cowen**, Cathie Wood 木头姐 |
| English finance | Treasury, SPY, Squeeze, timing the market, buy the dip, V反, CDS, Infra |
| Homophones | 流逝→牛市, 掰得低→buy the dip, 翻船, 吹牛 (not “train you”), macro not markle |
| Chart talk | 五年均线, 收十字星, Fibonacci, 6300**点**, 橘黄线, 五MA |
| Channel in-joke | WAL (Write-Ahead Logging), not “vlog” |
| Yield typo | 4289→**4.89** |

## Still unclear (you marked in ep1)

- **“flag rate”** — left as `flag rate （？？）`; likely “**cycle**” or TA term? Add to `glossary.py` when decided.

## Ep1-only manual nuance

Some lines are context-specific (exact chart levels, `786`→`6600`, play out, etc.). Prefer adding **phrase-level** rules, not single characters, to avoid breaking other episodes.