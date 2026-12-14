#!/usr/bin/env python3
"""
Rebuild ep1.srt from Whisper ASR + legacy fill for hallucination gaps.
Uses all non-hallucinated ASR cues; legacy .bak fills times ASR did not cover.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "episodes" / "ep1"))

from fix_srt import fix_chinese  # noqa: E402

EP1 = REPO / "episodes" / "ep1"
# Full episode: MPS re-transcribe (fewer hallucinations after intro).
MAIN_ASR_PATH = EP1 / "ep1.asr.srt"
# Intro (~0–2 min): CPU large-v3 reads more naturally (longer cues); MPS over-splits.
INTRO_ASR_PATH = EP1 / "ep1.asr.cpu.srt"
SRT_PATH = EP1 / "ep1.srt"
BACKUP_PATH = EP1 / "ep1.srt.bak"

# Switch from intro ASR to main ASR at this timestamp (seconds).
INTRO_HANDOFF_SEC = 117.5

# Legacy cue text fully covered by good ASR overlap is skipped (threshold).
LEGACY_COVERAGE_SKIP = 0.45

# CPU intro: skip duplicate ASR cue indices (1-based).
INTRO_SKIP_INDICES = {12, 13}
INTRO_MAX_INDEX = 17

ASR_EXTRA_RULES: list[tuple[str, str]] = [
    ("Alan & Brian", "Allen and Brian"),
    ("老韭菜们的投机日记", "老韭菜投机日记"),
    ("对,我是Alan", "对，我是 Allen"),
    ("对,我是Allen", "对，我是 Allen"),
    ("A股那一科", "A股市场"),
    ("从204到164", "从 6124 到 1664"),
    ("美股重来", "美股来了"),
    ("熊市中期", "熊市周期"),
    ("JSON HUANG", "黄仁勋"),
    ("NVIDIA的JSON HUANG", "NVDA，黄仁勋"),
    ("好好的研究了一下", "好好研究了一下"),
    ("币圈这个。", "币圈 MV 无所谓。"),
    ("A股那一课时候", "A股市场的时候"),
    ("A股那一课", "A股市场"),
    ("从124到164", "从 6124 到 1664"),
    ("老韭菜的投机日记", "老韭菜投机日记"),
    ("对 我是Allen", "对，我是 Allen"),
    ("流逝中", "牛市中"),
    ("周期的流逝中", "周期的牛市中"),
    ("掰得低", "buy the dip"),
]


def ts(timestr: str) -> float:
    timestr = timestr.strip().replace(".", ",")
    h, m, rest = timestr.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def parse_blocks_timed(path: Path) -> list[dict]:
    blocks = []
    for chunk in re.split(r"\n\n+", path.read_text(encoding="utf-8").strip()):
        lines = chunk.split("\n")
        if len(lines) < 3:
            continue
        t_line = lines[1]
        t0_s, t1_s = (x.strip() for x in t_line.split("-->"))
        texts = lines[2:]
        blocks.append(
            {
                "index": int(lines[0]),
                "time": t_line,
                "t0": ts(t0_s),
                "t1": ts(t1_s),
                "texts": texts,
                "zh": texts[0] if texts else "",
                "en": texts[1] if len(texts) > 1 else "",
            }
        )
    return blocks


def apply_extra_rules(text: str) -> str:
    for old, new in ASR_EXTRA_RULES:
        text = text.replace(old, new)
    return text


def is_hallucination(text: str) -> bool:
    if text.count("一个月之后所有机构预测100") >= 2:
        return True
    if text.count("一个月之后所有机构预测") >= 4:
        return True
    if text.count("你可以按照你的价值去做") >= 3:
        return True
    if len(text) > 180 and "你可以按照你的价值去做" in text and text.count("你可以按照") >= 2:
        return True
    return False


def trim_hallucination_tail(text: str) -> str:
    patterns = [
        r"(一个月之后所有机构预测100,?)+",
        r"(一个月之后所有的机构预测500,一个月之后所有机构预测100,?)+",
        r"(你可以按照你的价值去做,?)+",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            text = text[: m.start()].rstrip("，, ")
    return text


def fix_asr_chinese(text: str) -> str:
    text = trim_hallucination_tail(text)
    text = apply_extra_rules(text)
    text = fix_chinese(text)
    return text.replace("managerr", "manager").strip()


def covered_fraction(t0: float, t1: float, ranges: list[tuple[float, float]]) -> float:
    dur = max(t1 - t0, 0.001)
    cov = sum(max(0.0, min(t1, b1) - max(t0, b0)) for b0, b1 in ranges)
    return cov / dur


def format_cue(cue: int, time_line: str, zh: str) -> str:
    return f"{cue}\n{time_line}\n{zh}\n"


def collect_good_blocks(
    blocks: list[dict],
    *,
    t_min: float | None = None,
    t_max: float | None = None,
    max_index: int | None = None,
    skip_indices: set[int] | None = None,
    seen_text: set[str] | None = None,
) -> tuple[list[dict], list[tuple[float, float]]]:
    skip_indices = skip_indices or set()
    seen_text = seen_text if seen_text is not None else set()
    good: list[dict] = []
    ranges: list[tuple[float, float]] = []
    for b in blocks:
        if b["index"] in skip_indices:
            continue
        if max_index is not None and b["index"] > max_index:
            continue
        if t_min is not None and b["t1"] < t_min:
            continue
        if t_max is not None and b["t0"] > t_max:
            continue
        zh = fix_asr_chinese(b["zh"])
        if not zh or is_hallucination(zh):
            continue
        if zh in seen_text:
            continue
        seen_text.add(zh)
        good.append({**b, "zh": zh})
        ranges.append((b["t0"], b["t1"]))
    return good, ranges


def main() -> int:
    if not MAIN_ASR_PATH.is_file():
        print(f"Missing main ASR: {MAIN_ASR_PATH}", file=sys.stderr)
        return 1
    if not INTRO_ASR_PATH.is_file():
        print(f"Missing intro ASR: {INTRO_ASR_PATH}", file=sys.stderr)
        return 1
    legacy_src = SRT_PATH
    if not legacy_src.is_file():
        print(f"Missing SRT: {legacy_src}", file=sys.stderr)
        return 1

    if not BACKUP_PATH.exists():
        BACKUP_PATH.write_text(legacy_src.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"Backed up → {BACKUP_PATH}")
    else:
        legacy_src = BACKUP_PATH

    legacy = parse_blocks_timed(legacy_src)
    intro_asr = parse_blocks_timed(INTRO_ASR_PATH)
    main_asr = parse_blocks_timed(MAIN_ASR_PATH)

    seen_text: set[str] = set()
    intro_good, ranges = collect_good_blocks(
        intro_asr,
        t_max=INTRO_HANDOFF_SEC + 0.5,
        max_index=INTRO_MAX_INDEX,
        skip_indices=INTRO_SKIP_INDICES,
        seen_text=seen_text,
    )
    main_good, main_ranges = collect_good_blocks(
        main_asr,
        t_min=INTRO_HANDOFF_SEC,
        seen_text=seen_text,
    )
    ranges.extend(main_ranges)
    legacy_fill = [
        b
        for b in legacy
        if covered_fraction(b["t0"], b["t1"], ranges) < LEGACY_COVERAGE_SKIP
    ]

    events: list[tuple[float, str, dict]] = []
    events.extend((b["t0"], "asr", b) for b in intro_good)
    events.extend(
        (b["t0"], "asr", b)
        for b in main_good
        if b["t0"] >= INTRO_HANDOFF_SEC - 0.05
    )
    events.extend((b["t0"], "legacy", b) for b in legacy_fill)
    events.sort(key=lambda x: (x[0], 0 if x[1] == "asr" else 1))

    out: list[str] = []
    for cue_num, (_, kind, b) in enumerate(events, start=1):
        if kind == "asr":
            zh = b["zh"]
        else:
            zh = fix_chinese(b["zh"])
        out.append(format_cue(cue_num, b["time"], zh))

    SRT_PATH.write_text("\n".join(out), encoding="utf-8")
    asr_sec = sum(b["t1"] - b["t0"] for b in intro_good) + sum(
        b["t1"] - b["t0"] for b in main_good if b["t0"] >= INTRO_HANDOFF_SEC - 0.05
    )
    print(
        f"Wrote {len(out)} cues "
        f"({len(intro_good)} intro CPU + {len(main_good)} main MPS + "
        f"{len(legacy_fill)} legacy gap-fill, ~{asr_sec / 60:.1f} min ASR) → {SRT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())