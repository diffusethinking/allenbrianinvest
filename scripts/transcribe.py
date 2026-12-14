#!/usr/bin/env python3
"""
Transcribe an episode MP4 to SRT using faster-whisper + ffmpeg (via av).

Example:
  .venv/bin/python scripts/transcribe.py episodes/ep1/*.mp4 -o episodes/ep1/ep1.asr.srt
"""
from __future__ import annotations

import argparse
import platform
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT / "episodes") not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT / "episodes"))
try:
    from glossary import WHISPER_INITIAL_PROMPT as _DEFAULT_PROMPT
except ImportError:
    _DEFAULT_PROMPT = (
        "Allen and Brian，老韭菜投机日记，美股，比特币，buy the dip，pandemic。"
    )


def _cuda_available() -> bool:
    try:
        import ctranslate2

        return bool(ctranslate2.get_cuda_device_count())
    except Exception:
        return False


def format_timestamp(seconds: float) -> str:
    if seconds < 0:
        seconds = 0
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis == 1000:
        secs += 1
        millis = 0
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def extract_audio_wav(video: Path) -> Path:
    """16 kHz mono WAV for Whisper (via ffmpeg; avoids PyAV MP4 issues)."""
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp.close()
    wav = Path(tmp.name)
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(video),
        "-vn",
        "-ar",
        "16000",
        "-ac",
        "1",
        "-c:a",
        "pcm_s16le",
        str(wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return wav


def load_wav_float32(wav: Path, sample_rate: int = 16000) -> np.ndarray:
    with wave.open(str(wav), "rb") as wf:
        if wf.getframerate() != sample_rate:
            raise ValueError(f"Expected {sample_rate} Hz WAV, got {wf.getframerate()}")
        if wf.getnchannels() != 1:
            raise ValueError(f"Expected mono WAV, got {wf.getnchannels()} channels")
        frames = wf.readframes(wf.getnframes())
    return np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0


def write_srt(segments, path: Path) -> int:
    lines: list[str] = []
    for i, segment in enumerate(segments, start=1):
        text = (segment.text or "").strip()
        if not text:
            continue
        start = format_timestamp(segment.start)
        end = format_timestamp(segment.end)
        lines.append(f"{i}\n{start} --> {end}\n{text}\n")
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Transcribe video to SRT (faster-whisper)")
    parser.add_argument("video", type=Path, help="Input .mp4 or other video")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output .srt path (default: <video_stem>.asr.srt next to video)",
    )
    parser.add_argument(
        "--model",
        default="large-v3",
        help="Whisper model size (default: large-v3; try medium for speed)",
    )
    parser.add_argument(
        "--language",
        default="zh",
        help='Language code passed to Whisper (default: zh). Use "" to auto-detect.',
    )
    parser.add_argument(
        "--device",
        default="auto",
        choices=("auto", "cpu", "cuda", "mps"),
        help="Inference device (default: auto → mps on Apple Silicon, else cpu)",
    )
    parser.add_argument(
        "--condition-on-previous-text",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="Feed prior text into next window (default: off; reduces repetition loops)",
    )
    parser.add_argument(
        "--compute-type",
        default="default",
        help='ctranslate2 type: default, int8, int8_float16, float16 (default: "default")',
    )
    parser.add_argument(
        "--prompt",
        default=_DEFAULT_PROMPT,
        help="Initial prompt to bias recognition (names and jargon)",
    )
    args = parser.parse_args()

    video = args.video.expanduser().resolve()
    if not video.is_file():
        print(f"Video not found: {video}", file=sys.stderr)
        return 1

    out = args.output
    if out is None:
        out = video.with_name(video.stem + ".asr.srt")
    else:
        out = out.expanduser().resolve()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("Install deps: python3 -m venv .venv && .venv/bin/pip install -r requirements-transcribe.txt", file=sys.stderr)
        return 1

    device = args.device
    if device == "auto":
        if platform.machine() == "arm64" and platform.system() == "Darwin":
            device = "mps"
        elif _cuda_available():
            device = "cuda"
        else:
            device = "cpu"

    compute_type = args.compute_type
    if compute_type == "default":
        if device == "cpu":
            compute_type = "int8"
        else:
            compute_type = "float16"

    print(f"Loading model {args.model!r} ({device}, {compute_type})…", flush=True)
    model = WhisperModel(args.model, device=device, compute_type=compute_type)

    language = args.language.strip() or None
    wav: Path | None = None
    try:
        print(f"Extracting audio from {video.name}…", flush=True)
        wav = extract_audio_wav(video)
        print(f"Transcribing ({wav.stat().st_size // 1024} KiB WAV)…", flush=True)
        audio = load_wav_float32(wav)
        segments, info = model.transcribe(
            audio,
            language=language,
            initial_prompt=args.prompt,
            condition_on_previous_text=args.condition_on_previous_text,
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=500),
            beam_size=5,
            compression_ratio_threshold=2.4,
            log_prob_threshold=-1.0,
            no_speech_threshold=0.6,
            temperature=0.0,
        )

        # segments is a generator; materialize while writing
        segment_list = list(segments)
        print(f"Detected language: {info.language} ({info.language_probability:.2%})", flush=True)

        count = write_srt(segment_list, out)
        print(f"Wrote {count} cues to {out}", flush=True)
        return 0
    finally:
        if wav is not None:
            wav.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())