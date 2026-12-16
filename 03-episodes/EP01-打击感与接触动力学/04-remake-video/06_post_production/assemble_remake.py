#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Post-production assembly script for AI-STRIKE-1MP4 (720p, 47.433s, 30fps).

Aligned to original 1.mp4 (Contact Dynamics + Lighting Interaction):
- 10 Vidu HappyWan units trimmed per 04_video_prompts/unit_map.md (47.433s)
- Fish Audio voiceover (02_assets/fish_voiceover.mp3)
- Synchronized kinetic PNG overlays + Microsoft YaHei ASS subtitles + SFX accents

Usage:
    uv run python assemble_remake.py
    uv run python assemble_remake.py --dry-run
    uv run python assemble_remake.py --voiceover ..\02_assets\fish_voiceover.mp3
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = PROJECT_ROOT.parent
UNITS_DIR = PROJECT_ROOT / "99_renders" / "video_units"
OVERLAYS_DIR = PROJECT_ROOT / "06_post_production" / "_overlays"
ASS_FILE = PROJECT_ROOT / "06_post_production" / "subtitles_contact_dynamics.ass"
OUT_FINAL = PROJECT_ROOT / "99_renders" / "remake_final_720p.mp4"
TEMP_DIR = PROJECT_ROOT / "06_post_production" / "_build"

DEFAULT_VO = PROJECT_ROOT / "02_assets" / "fish_voiceover.mp3"
DEFAULT_BGM = Path(__file__).resolve().parents[4] / "02-shared-assets" / "迈巴赫进行曲.mp3"
TOTAL_DURATION_S = 47.433

# Exact 47.433s unit trims from 04_video_prompts/unit_map.md
UNIT_CLIPS = [
    ("G01", 3.533),  # 0.000-3.533s:  #01-#04
    ("G02", 5.534),  # 3.533-9.067s:  #05-#08
    ("G03", 2.366),  # 9.067-11.433s: #09-#12
    ("G04", 3.234),  # 11.433-14.667s:#13-#16
    ("G05", 2.800),  # 14.667-17.467s:#17-#20
    ("G06", 3.700),  # 17.467-21.167s:#21-#24
    ("G07", 8.600),  # 21.167-29.767s:#25-#28 (UI popup slow-mo window at 23.47-26.40s)
    ("G08", 5.666),  # 29.767-35.433s:#29-#32
    ("G09", 3.734),  # 35.433-39.167s:#33-#36
    ("G10", 8.266),  # 39.167-47.433s:#37-#40
]

# Sleek kinetic PNG overlays synchronized to 1.mp4 Contact Dynamics cues
OVERLAY_TIMELINE = [
    ("title_open.png", 0.15, 1.50),
    ("tag_topic.png", 1.55, 3.48),
    ("tag_pro.png", 3.60, 6.40),
    ("tag_pain.png", 6.45, 8.45),
    ("turn_gap.png", 8.60, 11.40),
    ("mech_1.png", 11.45, 16.60),
    ("mech_2.png", 14.35, 16.60),
    ("mech_3.png", 16.65, 18.80),
    ("tag_trio_cd.png", 18.90, 22.30),
    ("ui_card_cd.png", 23.55, 26.35),
    ("tag_cd_detail.png", 26.45, 33.40),
    ("tag_li_detail.png", 33.45, 41.45),
    ("skill_card.png", 44.20, 47.433),
    ("cta_345.png", 45.80, 47.433),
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
    return ""


def check_inputs(voiceover: Path, bgm: Path) -> list[str]:
    missing = []
    for unit_id, _ in UNIT_CLIPS:
        p = UNITS_DIR / f"{unit_id}.mp4"
        if not p.exists():
            missing.append(str(p))
    for png_name, _, _ in OVERLAY_TIMELINE:
        p = OVERLAYS_DIR / png_name
        if not p.exists():
            missing.append(str(p))
    for asset in (ASS_FILE, voiceover, bgm):
        if not asset.exists():
            missing.append(str(asset))
    return missing


def run_ffmpeg(cmd: list[str], dry_run: bool) -> None:
    print("CMD:", " ".join(cmd))
    if not dry_run:
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if res.returncode != 0:
            raise RuntimeError(res.stderr)


def assemble(voiceover: Path, bgm: Path, dry_run: bool) -> None:
    ffmpeg = find_ffmpeg()
    if not ffmpeg and not dry_run:
        sys.exit("ERROR: ffmpeg not found.")
    ffmpeg = ffmpeg or "ffmpeg"

    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    trimmed_list = []

    # Step 1: Trim & normalize G01-G10 to 1280x720 @ 30fps
    for unit_id, dur in UNIT_CLIPS:
        src = UNITS_DIR / f"{unit_id}.mp4"
        dst = TEMP_DIR / f"{unit_id}_trim.mp4"
        trimmed_list.append(dst)
        cmd = [
            ffmpeg, "-y", "-i", str(src), "-t", f"{dur:.3f}",
            "-vf", "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,setsar=1",
            "-c:v", "libx264", "-preset", "fast", "-crf", "18",
            "-c:a", "aac", "-ar", "44100", "-ac", "2", str(dst),
        ]
        run_ffmpeg(cmd, dry_run)

    # Step 2: Concat G01-G10 (47.433s total)
    concat_txt = TEMP_DIR / "concat.txt"
    concat_txt.write_text(
        "\n".join(f"file '{p.as_posix()}'" for p in trimmed_list), encoding="utf-8"
    )
    base_video = TEMP_DIR / "base_47s.mp4"
    run_ffmpeg(
        [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(base_video)],
        dry_run,
    )

    # Step 3: Build filter_complex for impact flash pulses + clean ASS subtitles + 14 crisp kinetic PNGs
    inputs = ["-i", str(base_video), "-i", str(voiceover), "-i", str(bgm)]
    for png_name, _, _ in OVERLAY_TIMELINE:
        inputs.extend(["-i", str(OVERLAYS_DIR / png_name)])

    ass_escaped = ASS_FILE.as_posix().replace(":", "\\:")
    vf_steps = [
        f"[0:v]format=yuv420p,"
        f"eq=saturation=0:contrast=2.1:enable='between(t,14.67,14.74)+between(t,15.33,15.40)+between(t,18.87,18.94)+between(t,23.40,23.47)',"
        f"subtitles='{ass_escaped}'[v0]"
    ]

    prev = "[v0]"
    for idx, (_png, st, en) in enumerate(OVERLAY_TIMELINE):
        in_idx = 3 + idx
        nxt = f"[v{idx + 1}]"
        vf_steps.append(f"{prev}[{in_idx}:v]overlay=0:0:enable='between(t,{st:.3f},{en:.3f})'{nxt}")
        prev = nxt
    vf_steps[-1] = vf_steps[-1].rsplit("[", 1)[0] + "[vout]"

    # Audio mix: clean Fish Audio voiceover (1.0) + new BGM with subtle sidechain ducking
    # Note: intentionally excludes [0:a] (old BGM) and out/1/sfx/ (contained leaked original 1.mp4 vocals).
    fade_out_st = TOTAL_DURATION_S - 1.8
    a_steps = [
        "[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.0,asplit=2[vo_mix][vo_sc]",
        (
            f"[2:a]atrim=0:{TOTAL_DURATION_S:.3f},asetpts=PTS-STARTPTS,"
            f"aresample=44100,aformat=channel_layouts=stereo,"
            f"afade=t=in:st=0:d=0.4,afade=t=out:st={fade_out_st:.3f}:d=1.8,volume=0.22[bgm_raw]"
        ),
        "[bgm_raw][vo_sc]sidechaincompress=threshold=0.04:ratio=3:attack=25:release=250[bgm_duck]",
        "[vo_mix][bgm_duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
    ]

    filter_complex = ";".join(vf_steps + a_steps)

    cmd_final = [
        ffmpeg, "-y", *inputs,
        "-filter_complex", filter_complex,
        "-map", "[vout]", "-map", "[aout]",
        "-t", f"{TOTAL_DURATION_S:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
        "-c:a", "aac", "-b:a", "192k", str(OUT_FINAL),
    ]
    run_ffmpeg(cmd_final, dry_run)


def main() -> int:
    ap = argparse.ArgumentParser(description="Assemble 47.433s 720p remake with Fish Audio VO + BGM.")
    ap.add_argument("--voiceover", default=str(DEFAULT_VO), help="Path to voiceover MP3/WAV")
    ap.add_argument("--bgm", default=str(DEFAULT_BGM), help="Path to background music MP3/WAV")
    ap.add_argument("--dry-run", action="store_true", help="Print commands and check inputs without rendering")
    args = ap.parse_args()

    vo_path = Path(args.voiceover).resolve()
    bgm_path = Path(args.bgm).resolve()
    missing = check_inputs(vo_path, bgm_path)
    if missing:
        print(f"MISSING INPUTS ({len(missing)}):")
        for m in missing:
            print("  -", m)
        if not args.dry_run:
            return 1

    assemble(vo_path, bgm_path, dry_run=args.dry_run)
    print(f"DONE (dry_run={args.dry_run}) -> {OUT_FINAL}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
