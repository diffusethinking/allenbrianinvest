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

## Learned from ep2 (manual pass on `ep2.srt`)

Whisper drops a zero or the 万 when reading chart levels. Do not auto-scale numbers; check the chart. Examples from this episode: `4100`→4万1, `4800`→48000, `6800`→68000, `633`→6千3, `738,000`→38,000, `3438`→4万7、4万8, `5万亿`→5万1, `50915`→50995.

| Heard as | They said |
|----------|-----------|
| 三天周期 / 四天周期 | **四年周期**（三年熊市，一年牛市） |
| Meter / Lightyear | mid-term，mid-late year |
| 3DD、一部分 CAD | **CVDD** |
| balanced price | **balance price** |
| Autumn / PySqBottom | Pi Cycle Bottom；price 信号是 **Bottom Price** |
| 死差 | **死叉**（150D EMA） |
| FTS | **FTX** |
| 扫忙、闭幕、诺观、升跌、破误 | 扫盲、必摸、乐观、**深跌**、破过 |
| 无尔 | work |
| 漏 / 单独的「比」在谈底部时 | low / **底** |
| reset、resetion、reciter | **recession** |
| Boz、quad、GDP为复制 | bonds、quarter、GDP 为**负值** |
| NVIDIA 7 Plus | **Magnificent 7** Plus |
| 标普外、标股、W500 | 标普500；这一期「各国」实际是 **标普500个股** |
| Ribbon / rebuy、10万元一磅、一颗牛排 | ribeye、10块钱一磅、一盒牛排 |
| 天然气 | **切身体会** |
| 30岁之前、20分出地 | **3月份**之前、2月份触底 |
| 两个地方 | 两个礼拜 |
| wire lag | very likely |
| 每年出明天方式 | **美联储明天放水** |
| 179年、在下面排了 | 179**天**、在下面**盘**了 |
| 网站「比特币这个网站」 | **BITBO** |
| count out（初稿猜错） | **count on** |
| 萨姆法则 | **Sahm Rule**（Claudia Sahm；口播听起来像 Sam） |

英文口头禅按第一期留着：play out、hold、realized price、below、trigger、safe card、stored value assets.

## Learned from ep3 (manual pass on `ep3.srt`)

Whisper rarely writes the ticker **MSTR** on the first try. Heard as MICR, MSDR, MSCR, MSTL, MHDR, MHCR, MSDL, MNSTR, and once each MTR / MSR. Preferred products: **STRC / STRD / STRK**. Premium multiple is **mNAV** (heard as MAV, MV, NV, RNAV). Michael **Saylor**. 2x ETF issuer is **ProShares** (heard as Porsche). Fee 「千分之二来五」 is **千分之二点五**. Perp cost is **funding fee** (heard as founding fish / founding fee). 折价, not 拙价.

On-screen asides they kept: 「（样子）」「Dilute（稀释）」「（貌似口误，低于1）」「noise （太多噪音）」「微布（？？）」.

`#565`–`#566` read together: 「往上走的概率要 / 大于往下走的概率」. The deleted 「低」 was the ASR error.

## Learned from ep5 (manual pass on `ep5.srt`)

Gold times ten is the bitcoin comparison: 3700 → 3万7, a sweep to **3400** (heard as 三阶字, not 三角形) → 3万5、3万4. Fib level is **0.618** (heard as 0.018) and **0.786**. Chart marks in the February/June date loop are **低点**, including 「这个地点」.

**Ben Cowen** (Bankoven, 奔空, 奔). **浮亏** (复盔), **all-in** (欧盈), **V反** (违反), **GDP负** (gta付), quarter **负值** (复制), **Zoom In** (足印), **着魔** (着火), 模型 **失效** (事象), narrative **follow** the price, **提前反映** (底下反映). 「留一期讲」, not 假/一些.

`#3` keeps the aside 「57800(应该是口误）」. The parenthesis is an ASCII `(` and a fullwidth `）`.

`#323` is still 「balance price一下」. `#329` and `#331` in the same stretch are 「以下」. `#321` is 「救火」; the cues around it say 「救场」.

## Learned from ep4 (manual pass on `ep4.srt`)

Topic words: **DXY** (Dixie), **gold / XAU**, **Santa Rally** (not Ready), **斐波那契** (飞波大气、菲布纳企业), **V反**, **RSI** (RA), **Ben Cowen** (Bankoan), **NVIDIA** (Amedia), gap edges **上沿 / 下半沿** (上半眼、下半眼). Candle: 大音线 → **大阴线**.

Draft guesses the edit overrode: 「5到6300」 is **不到6300**, not 跌到. 「创底」 is **创顶**, not 创高. 「切不切900多人」 is **剩下**. 「各位树人」 is **个位数人**. 「最时间最大致」 is **时间最大值**. The broken 「基线」 lines are **7000**. One 「今天的BTC」 is **今天的DXY**.

`#90`–`#91` and `#525` 「删掉」 stay: those are deleting a drawing. The other 「删」 lines are **Share**.

Still open in the file: `#102` `89984 （？？）` beside MA400 at 6967. `#208` 「古怪 （？）」. `#319` `time market` (likely timing the market). `#801` 「一个是故事」.

## Ep3 leftovers applied in `ep3.srt`

funding fee, 十一月份, mNAV, 不开盘, 3万7, 40块钱出头, 11月7号, 「反而倒是创了新低」, and the last two MSR cues. Leave the spoken 200月均线 / 200月月线 / 200月月均线 as said.

## Ep2 leftovers applied in `ep2.srt`

- `#11` keeps the aside 「（好像说反了）」: the line says 三年熊市一年牛市; Allen meant 三年牛市、一年熊市.
- `#112` 闭幕 → 必摸. `#113`、`#116` CAD → CVDD. `#119` balanced price → balance price.
- `#198` Bottum → Bottom. `#687`、`#689` 死差 → 死叉. `#189`–`#190` Work → work.