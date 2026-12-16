#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Fish Audio voiceover aligned to original 1.mp4 (47.433s, Contact Dynamics).

Cues are grounded in:
- remake_project/01_story_and_script/02_script.md
- out/1/video/packaging.md (exact on-screen timing from 1.mp4)

Produces:
- Individual raw & time-fitted WAV clips in remake_project/02_assets/fish_vo_clips/
- Combined 47.433s voiceover MP3 at remake_project/02_assets/fish_voiceover.mp3

Usage:
    uv run python dub_remake_project.py --dry-run
    uv run python dub_remake_project.py --model s2.1-pro-free
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import wave
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = Path(__file__).resolve().parents[4]
SKILL_SCRIPTS_DIR = WORKSPACE_ROOT / ".agents" / "skills" / "daily-breakdown-studio" / "scripts"
if str(SKILL_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS_DIR))

from fish_tts import DEFAULT_REFERENCE_ID, load_api_key, resolve_reference_id, synthesize_tts

DEFAULT_CLIPS_DIR = PROJECT_ROOT / "02_assets" / "fish_vo_clips"
DEFAULT_OUT_MP3 = PROJECT_ROOT / "02_assets" / "fish_voiceover.mp3"
TOTAL_DURATION_S = 47.433


@dataclass(frozen=True)
class VoiceCue:
    index: int
    start_s: float
    end_s: float
    spoken_text: str


# Exact 1.mp4 (47.433s) verbatim narration timeline (verified from out/1/audio_full.mp3)
CUES_1_MP4: list[VoiceCue] = [
    VoiceCue(1, 0.15, 3.45, "一天拆解一个提示词，今天是 Contact Dynamics，接触动力学。"),
    VoiceCue(2, 3.55, 6.35, "为什么别人做的 AI 视频，光影真实，撞击感强，"),
    VoiceCue(3, 6.40, 8.45, "你一做，人物却像漂浮在空气里？"),
    VoiceCue(4, 8.55, 11.40, "核心差距就在于这个 Contact Dynamics，接触动力学。"),
    VoiceCue(5, 11.45, 17.20, "它可以根据物体的接触点、受力方向和运动惯性，让碰撞产生合理的反作用力、形变和环境反馈。"),
    VoiceCue(6, 17.25, 22.30, "AI 视频中的人物动作、打斗碰撞、物体交互、光影变化等，都靠这个提升画面真实感。"),
    VoiceCue(7, 22.35, 23.45, "提示词这么写："),
    VoiceCue(8, 23.50, 30.25, "强化 Contact Dynamics，接触动力学，根据接触点与受力方向，生成动量传递、惯性反馈及次级运动，"),
    VoiceCue(9, 30.30, 33.40, "确保物理反馈与光照变化和主体动作同步。"),
    VoiceCue(10, 33.45, 39.00, "再加上 Lighting Interaction，动态光源交互，让光源实时影响周围物体的受光、反射与动态阴影，"),
    VoiceCue(11, 39.05, 41.45, "确保画面里的光真正影响周围环境。"),
    VoiceCue(12, 41.50, 44.15, "别再只写真实的打击感，或者炫酷的光影效果，"),
    VoiceCue(13, 44.20, 47.35, "我已经把这个整理成 Skill 了，三四五，自己研究。"),
]


def find_ffmpeg() -> str:
    hit = shutil.which("ffmpeg")
    if hit:
        return hit
    for cand in (
        r"D:\projects\ffmpeg-7.1-essentials_build\bin\ffmpeg.exe",
        r"D:\projects\Doubao\tools\ffmpeg\bin\ffmpeg.exe",
    ):
        if Path(cand).exists():
            return cand
    raise FileNotFoundError("ffmpeg executable not found.")


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def _atempo_chain(factor: float) -> str:
    """Build valid FFmpeg atempo filter chain (each stage within [0.5, 2.0])."""
    stages: list[str] = []
    rem = factor
    while rem > 2.0:
        stages.append("atempo=2.0")
        rem /= 2.0
    while rem < 0.5:
        stages.append("atempo=0.5")
        rem /= 0.5
    stages.append(f"atempo={rem:.6f}")
    return ",".join(stages)


def _run(cmd: list[str]) -> None:
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"Command failed ({res.returncode}): {' '.join(cmd)}\n{res.stderr}")


def trim_and_fit_clip(
    ffmpeg: str,
    raw_wav: Path,
    fitted_wav: Path,
    *,
    max_dur: float,
) -> tuple[float, float, float]:
    """Trim leading/trailing silence and fit duration <= max_dur if needed."""
    tmp_trim = fitted_wav.with_name(fitted_wav.stem + "_trim.wav")
    trim_filter = (
        "silenceremove=start_periods=1:start_duration=0:start_threshold=-42dB,"
        "areverse,"
        "silenceremove=start_periods=1:start_duration=0:start_threshold=-42dB,"
        "areverse,"
        "aresample=44100,aformat=sample_fmts=s16:channel_layouts=stereo"
    )
    _run([ffmpeg, "-y", "-i", str(raw_wav), "-af", trim_filter, str(tmp_trim)])
    trimmed_dur = wav_duration(tmp_trim)
    if trimmed_dur <= 0.05:
        shutil.copy2(raw_wav, tmp_trim)
        trimmed_dur = wav_duration(tmp_trim)

    tempo = 1.0
    if trimmed_dur > max_dur and max_dur > 0.15:
        tempo = (trimmed_dur / max_dur) * 1.02
        af = f"{_atempo_chain(tempo)},afade=t=in:d=0.008,afade=t=out:st={max(0.0, max_dur - 0.015):.3f}:d=0.015"
        _run([ffmpeg, "-y", "-i", str(tmp_trim), "-af", af, "-t", f"{max_dur:.3f}", str(fitted_wav)])
        tmp_trim.unlink(missing_ok=True)
    else:
        af = f"afade=t=in:d=0.008,afade=t=out:st={max(0.0, trimmed_dur - 0.012):.3f}:d=0.012"
        _run([ffmpeg, "-y", "-i", str(tmp_trim), "-af", af, str(fitted_wav)])
        tmp_trim.unlink(missing_ok=True)

    fitted_dur = wav_duration(fitted_wav)
    return trimmed_dur, fitted_dur, tempo


def mix_timeline(
    ffmpeg: str,
    entries: list[tuple[Path, float]],
    out_mp3: Path,
    *,
    total_dur: float = TOTAL_DURATION_S,
) -> None:
    """Place all fitted clips at exact start timestamps and mix to a single MP3."""
    inputs: list[str] = []
    filter_parts: list[str] = []
    labels: list[str] = []

    for idx, (clip_path, start_s) in enumerate(entries):
        inputs.extend(["-i", str(clip_path)])
        ms = int(round(start_s * 1000))
        lbl = f"[c{idx}]"
        filter_parts.append(f"[{idx}:a]adelay={ms}|{ms}{lbl}")
        labels.append(lbl)

    filter_parts.append(
        f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,"
        f"apad=whole_dur={total_dur:.3f},aresample=44100[aout]"
    )
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg,
        "-y",
        *inputs,
        "-filter_complex",
        ";".join(filter_parts),
        "-map",
        "[aout]",
        "-t",
        f"{total_dur:.3f}",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "192k",
        str(out_mp3),
    ]
    _run(cmd)


def main() -> int:
    ap = argparse.ArgumentParser(description="Dub remake_project matching original 1.mp4 (47.433s) narration.")
    ap.add_argument("--clips-dir", default=str(DEFAULT_CLIPS_DIR), help="Directory for per-line clips")
    ap.add_argument("--out", default=str(DEFAULT_OUT_MP3), help="Output combined voiceover MP3")
    ap.add_argument("--model", default="s3-pro", help="Fish Audio model header")
    ap.add_argument("--reference-id", default=None, help=f"Voice ID (default: {DEFAULT_REFERENCE_ID})")
    ap.add_argument("--speed", type=float, default=1.35, help="Base Fish Audio speech speed")
    ap.add_argument("--skip-existing", action="store_true", help="Reuse already synthesized raw WAVs")
    ap.add_argument("--dry-run", action="store_true", help="Print planned cues and slots without API calls")
    args = ap.parse_args()

    cues = CUES_1_MP4
    ref_id = resolve_reference_id(args.reference_id)
    clips_dir = Path(args.clips_dir)
    out_mp3 = Path(args.out)

    if args.dry_run:
        print(f"1.mp4 Contact Dynamics cues ({len(cues)} lines, {TOTAL_DURATION_S}s) | model={args.model} | reference_id={ref_id}")
        for cue in cues:
            slot = cue.end_s - cue.start_s
            print(f"  L{cue.index:02d} [{cue.start_s:5.2f}s -> {cue.end_s:5.2f}s | slot={slot:4.2f}s] {cue.spoken_text}")
        return 0

    api_key = load_api_key()
    ffmpeg = find_ffmpeg()

    # Clean stale clips when regenerating fresh
    if not args.skip_existing and clips_dir.exists():
        for old in clips_dir.glob("L*_*.wav"):
            old.unlink(missing_ok=True)
    clips_dir.mkdir(parents=True, exist_ok=True)

    manifest = []
    mix_entries: list[tuple[Path, float]] = []

    for cue in cues:
        max_dur = cue.end_s - cue.start_s
        raw_wav = clips_dir / f"L{cue.index:02d}_raw.wav"
        fitted_wav = clips_dir / f"L{cue.index:02d}_fit.wav"

        if not (args.skip_existing and raw_wav.is_file() and raw_wav.stat().st_size > 1000):
            synthesize_tts(
                cue.spoken_text,
                raw_wav,
                api_key=api_key,
                model=args.model,
                audio_format="wav",
                reference_id=ref_id,
                speed=args.speed,
            )

        trimmed_dur, fitted_dur, tempo = trim_and_fit_clip(
            ffmpeg,
            raw_wav,
            fitted_wav,
            max_dur=max_dur,
        )
        print(
            f"L{cue.index:02d} @ {cue.start_s:5.2f}s | slot={max_dur:4.2f}s | "
            f"trim={trimmed_dur:4.2f}s -> fit={fitted_dur:4.2f}s (tempo={tempo:.2f}x) | {cue.spoken_text}"
        )
        manifest.append(
            {
                "index": cue.index,
                "start_s": cue.start_s,
                "end_s": cue.end_s,
                "max_slot_s": round(max_dur, 3),
                "trimmed_s": round(trimmed_dur, 3),
                "fitted_s": round(fitted_dur, 3),
                "tempo": round(tempo, 3),
                "spoken_text": cue.spoken_text,
                "raw_wav": str(raw_wav),
                "fitted_wav": str(fitted_wav),
            }
        )
        mix_entries.append((fitted_wav, cue.start_s))

    mix_timeline(ffmpeg, mix_entries, out_mp3, total_dur=TOTAL_DURATION_S)
    manifest_path = clips_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"DONE -> {out_mp3} ({out_mp3.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
