#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Export EP01 remake timeline into an editable Jianying Pro (剪映专业版) draft.

Reuses the exact clips, trims, audio tracks, ASS cues, and 14 kinetic PNG overlays
defined in assemble_remake.py (zero duplicated timeline constants).

Usage:
    # Preview timeline & verify files (no pyJianYingDraft call needed for --dry-run)
    uv run --with pyJianYingDraft python export_jianying_draft.py --dry-run

    # Export to default JianyingPro Drafts folder (or specify --draft-dir)
    uv run --with pyJianYingDraft python export_jianying_draft.py
    uv run --with pyJianYingDraft python export_jianying_draft.py --draft-dir "C:/Users/<YOU>/AppData/Local/JianyingPro/User Data/Projects/com.lveditor.draft"
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

from assemble_remake import (
    ASS_FILE,
    DEFAULT_BGM,
    DEFAULT_VO,
    OVERLAY_TIMELINE,
    OVERLAYS_DIR,
    PROJECT_ROOT,
    TOTAL_DURATION_S,
    UNIT_CLIPS,
    UNITS_DIR,
    check_inputs,
)

DEFAULT_DRAFT_NAME = "EP01-打击感与接触动力学"


def default_jianying_drafts_dir() -> Path:
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        cand = Path(local_app) / "JianyingPro" / "User Data" / "Projects" / "com.lveditor.draft"
        if cand.exists():
            return cand
    return PROJECT_ROOT / "99_renders" / "jianying_drafts"


def _ass_time_to_srt(ts: str) -> str:
    """Convert ASS timestamp H:MM:SS.cs to SRT HH:MM:SS,mmm."""
    parts = ts.strip().split(":")
    h = int(parts[0])
    m = int(parts[1])
    sec_cs = parts[2].split(".")
    s = int(sec_cs[0])
    ms = int(sec_cs[1].ljust(2, "0")[:2]) * 10
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def convert_ass_to_srt(ass_path: Path, srt_path: Path) -> int:
    """Strip ASS styling tags and export clean timed SRT cues for Jianying import_srt."""
    cues: list[tuple[str, str, str]] = []
    for line in ass_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("Dialogue:"):
            continue
        fields = line.split(",", 9)
        if len(fields) < 10:
            continue
        start_srt = _ass_time_to_srt(fields[1])
        end_srt = _ass_time_to_srt(fields[2])
        clean_text = re.sub(r"\{[^}]*\}", "", fields[9]).replace("\\N", "\n").strip()
        if clean_text:
            cues.append((start_srt, end_srt, clean_text))

    blocks = [f"{idx}\n{st} --> {en}\n{txt}\n" for idx, (st, en, txt) in enumerate(cues, start=1)]
    srt_path.write_text("\n".join(blocks), encoding="utf-8")
    return len(cues)


def allocate_overlay_lanes(timeline: list[tuple[str, float, float]]) -> list[list[tuple[str, float, float]]]:
    """Greedy interval partitioning so overlapping PNG overlays land on separate Jianying tracks."""
    lanes: list[list[tuple[str, float, float]]] = []
    lane_ends: list[float] = []
    for item in sorted(timeline, key=lambda x: (x[1], x[2])):
        _png, st, en = item
        placed = False
        for i, last_end in enumerate(lane_ends):
            if st >= last_end - 1e-4:
                lanes[i].append(item)
                lane_ends[i] = en
                placed = True
                break
        if not placed:
            lanes.append([item])
            lane_ends.append(en)
    return lanes


def export_draft(
    draft_root: Path,
    draft_name: str,
    voiceover: Path,
    bgm: Path,
    ass_path: Path,
    width: int,
    height: int,
    dry_run: bool,
) -> int:
    missing = check_inputs(voiceover, bgm)
    if not ass_path.exists():
        missing.append(str(ass_path))
    if missing:
        print(f"MISSING INPUTS ({len(missing)}):", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        if not dry_run:
            return 1

    lanes = allocate_overlay_lanes(OVERLAY_TIMELINE)
    srt_path = ass_path.with_suffix(".srt")

    print(f"DRAFT_ROOT : {draft_root}")
    print(f"DRAFT_NAME : {draft_name} ({width}x{height}, {TOTAL_DURATION_S:.3f}s)")
    print(f"VIDEO_CLIPS: {len(UNIT_CLIPS)} sequential units -> track 'main_video'")
    print(f"OVERLAYS   : {len(OVERLAY_TIMELINE)} PNGs partitioned across {len(lanes)} track(s)")
    for idx, lane in enumerate(lanes, start=1):
        names = ", ".join(f"{name}({st:.2f}-{en:.2f}s)" for name, st, en in lane)
        print(f"  overlay_{idx}: {names}")
    print(f"AUDIO      : voiceover={voiceover.name} (vol=1.0), bgm={bgm.name} (vol=0.22, fade 0.4s/1.8s)")
    print(f"SUBTITLES  : {ass_path.name} -> {srt_path.name}")

    if dry_run:
        cue_count = convert_ass_to_srt(ass_path, srt_path) if ass_path.exists() else 0
        print(f"[DRY-RUN] Generated {srt_path.name} ({cue_count} cues); skipped pyJianYingDraft write.")
        return 0

    try:
        import pyJianYingDraft as draft
        from pyJianYingDraft import AudioSegment, ClipSettings, DraftFolder, TextStyle, TrackSpec, TrackType, VideoSegment, trange_seconds
    except ImportError:
        print("ERROR: pyJianYingDraft is required. Run with: uv run --with pyJianYingDraft python export_jianying_draft.py", file=sys.stderr)
        return 1

    cue_count = convert_ass_to_srt(ass_path, srt_path)
    draft_root.mkdir(parents=True, exist_ok=True)
    folder = DraftFolder(str(draft_root))
    script = folder.create_draft(draft_name, width, height, allow_replace=True)

    tracks = [
        TrackSpec(TrackType.audio, "bgm"),
        TrackSpec(TrackType.audio, "voiceover"),
        TrackSpec(TrackType.video, "main_video"),
        *[TrackSpec(TrackType.video, f"overlay_{i}") for i in range(1, len(lanes) + 1)],
        TrackSpec(TrackType.text, "subtitles"),
    ]
    script.append_tracks(tracks)

    # 1. Main video track (muted source audio, trimmed per unit_map.md)
    cursor = 0.0
    for unit_id, dur in UNIT_CLIPS:
        clip_path = str((UNITS_DIR / f"{unit_id}.mp4").resolve())
        seg = VideoSegment(
            clip_path,
            target_timerange=trange_seconds(cursor, duration=dur),
            source_timerange=trange_seconds(0.0, duration=dur),
            volume=0.0,
        )
        script.add_segment(seg, "main_video")
        cursor += dur

    # 2. Non-overlapping transparent PNG overlay tracks
    for idx, lane in enumerate(lanes, start=1):
        track_name = f"overlay_{idx}"
        for png_name, st, en in lane:
            png_path = str((OVERLAYS_DIR / png_name).resolve())
            seg = VideoSegment(
                png_path,
                target_timerange=trange_seconds(st, end=en),
            )
            script.add_segment(seg, track_name)

    # 3. Audio tracks (Voiceover clamped to actual audio length + BGM with fade in/out)
    vo_mat = draft.AudioMaterial(str(voiceover.resolve()))
    vo_dur = min(TOTAL_DURATION_S, vo_mat.duration / 1_000_000)
    vo_seg = AudioSegment(
        vo_mat,
        target_timerange=trange_seconds(0.0, duration=vo_dur),
        source_timerange=trange_seconds(0.0, duration=vo_dur),
        volume=1.0,
    )
    script.add_segment(vo_seg, "voiceover")

    bgm_mat = draft.AudioMaterial(str(bgm.resolve()))
    bgm_dur = min(TOTAL_DURATION_S, bgm_mat.duration / 1_000_000)
    bgm_seg = AudioSegment(
        bgm_mat,
        target_timerange=trange_seconds(0.0, duration=bgm_dur),
        source_timerange=trange_seconds(0.0, duration=bgm_dur),
        volume=0.22,
    )
    bgm_seg.add_fade("0.4s", "1.8s")
    script.add_segment(bgm_seg, "bgm")

    # 4. Imported SRT subtitles
    if cue_count > 0:
        script.import_srt(
            str(srt_path.resolve()),
            track_name="subtitles",
            text_style=TextStyle(size=5.0, color=(1.0, 1.0, 1.0), auto_wrapping=True),
            clip_settings=ClipSettings(transform_y=-0.8),
        )

    script.save()
    print(f"OK: Exported Jianying draft '{draft_name}' ({cue_count} subtitles) -> {draft_root / draft_name}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Export EP01 remake project into an editable Jianying Pro draft.")
    ap.add_argument("--draft-dir", default=str(default_jianying_drafts_dir()), help="JianyingPro Drafts root folder")
    ap.add_argument("--draft-name", default=DEFAULT_DRAFT_NAME, help="Output draft folder name")
    ap.add_argument("--voiceover", default=str(DEFAULT_VO), help="Voiceover MP3/WAV path")
    ap.add_argument("--bgm", default=str(DEFAULT_BGM), help="BGM MP3/WAV path")
    ap.add_argument("--ass", default=str(ASS_FILE), help="ASS subtitle file to convert and import")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=720)
    ap.add_argument("--dry-run", action="store_true", help="Check inputs, partition overlays, and write SRT without exporting draft")
    args = ap.parse_args()

    return export_draft(
        draft_root=Path(args.draft_dir).resolve(),
        draft_name=args.draft_name,
        voiceover=Path(args.voiceover).resolve(),
        bgm=Path(args.bgm).resolve(),
        ass_path=Path(args.ass).resolve(),
        width=args.width,
        height=args.height,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
