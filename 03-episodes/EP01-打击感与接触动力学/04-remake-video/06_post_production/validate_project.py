#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Automated structural & integrity validator for remake_project."""

import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "00_asset_registry.md"
SHOT_LIST = ROOT / "03_storyboard" / "shot_list.md"
UNIT_MAP = ROOT / "04_video_prompts" / "unit_map.md"
KF_DIR = ROOT / "99_renders" / "keyframes"


def parse_timecode_range(expr: str) -> tuple[float, float]:
    m = re.match(r"`?(\d+\.\d+)[–-](\d+\.\d+)s`?", expr.strip())
    if not m:
        raise ValueError(f"Bad timecode range: {expr}")
    return float(m.group(1)), float(m.group(2))


def check_shots() -> None:
    lines = SHOT_LIST.read_text(encoding="utf-8").splitlines()
    shots = []
    for ln in lines:
        if ln.startswith("| `#"):
            cols = [c.strip() for c in ln.strip("|").split("|")]
            shot_id = cols[0].strip("`")
            s, e = parse_timecode_range(cols[1])
            shots.append((shot_id, s, e))
    assert len(shots) == 40, f"Expected 40 shots, got {len(shots)}"
    for i in range(40):
        expected_id = f"#{i+1:02d}"
        assert shots[i][0] == expected_id, f"Expected {expected_id}, got {shots[i][0]}"
        if i > 0:
            gap = abs(shots[i][1] - shots[i - 1][2])
            assert gap <= 0.015, f"Time gap/overlap between {shots[i-1]} and {shots[i]}: {gap:.3f}s"
    assert abs(shots[0][1] - 0.0) < 0.001, "Shot 1 must start at 0.00s"
    assert abs(shots[-1][2] - 47.43) < 0.02, f"Last shot must end near 47.43s, got {shots[-1][2]}"
    print(f"SHOT_LIST OK: {len(shots)} continuous shots ({shots[0][1]:.2f}s -> {shots[-1][2]:.2f}s)")


def check_units() -> None:
    lines = UNIT_MAP.read_text(encoding="utf-8").splitlines()
    units = []
    for ln in lines:
        if ln.startswith("| **`G"):
            cols = [c.strip() for c in ln.strip("|").split("|")]
            uid = cols[0].strip("*` ")
            gs, ge = parse_timecode_range(cols[2])
            ls, le = parse_timecode_range(cols[3])
            assert abs(ls - 0.0) < 0.001, f"{uid} local start != 0.0: {ls}"
            assert abs((ge - gs) - (le - ls)) < 0.002, f"{uid} global vs local duration mismatch"
            units.append((uid, gs, ge))
    assert len(units) == 10, f"Expected 10 units, got {len(units)}"
    for i in range(1, len(units)):
        gap = abs(units[i][1] - units[i - 1][2])
        assert gap < 0.002, f"Unit gap {units[i-1]} -> {units[i]}: {gap}"
    print(f"UNIT_MAP OK: {len(units)} continuous units ({units[0][1]:.3f}s -> {units[-1][2]:.3f}s)")


def check_keyframes() -> None:
    files = sorted(KF_DIR.glob("*.png"))
    bad = []
    for p in files:
        im = Image.open(p)
        if im.size != (1920, 1088):
            bad.append((p.name, im.size))
    print(f"KEYFRAMES COUNT: {len(files)}/27 | Non-1920x1088: {bad}")
    for p in files:
        print(f"  - {p.name}: {Image.open(p).size} ({p.stat().st_size} B)")


def main() -> None:
    check_shots()
    check_units()
    check_keyframes()


if __name__ == "__main__":
    main()
