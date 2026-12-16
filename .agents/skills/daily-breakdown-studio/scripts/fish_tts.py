#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fish Audio TTS helper CLI and module for 韬知手记 / daily-breakdown-studio.

Reads FISH_API_KEY from the process environment or a local `.env` file in the
workspace root. Never hardcodes or logs secret credentials.

Examples:
    uv run python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py tts --text "你好世界" --out out/test.mp3
    uv run python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py tts --text-file script.txt --reference-id <ID> --out out/vo.mp3
    uv run python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py batch --input lines.json --out-dir out/vo_clips
    uv run python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py list-voices --search 解说
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

API_BASE = "https://api.fish.audio"
TTS_ENDPOINT = f"{API_BASE}/v1/tts"
MODELS_ENDPOINT = f"{API_BASE}/model"
DEFAULT_REFERENCE_ID = "ab5095ff9836466cb9615af7137ace99"
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent


def _parse_dotenv_file(env_path: Path) -> dict[str, str]:
    """Parse simple KEY=VALUE lines from a .env file without modifying os.environ."""
    values: dict[str, str] = {}
    if not env_path.is_file():
        return values
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            values[key] = val
    return values


def load_env_value(name: str, env_file: Path | None = None) -> str:
    """Return an environment variable from process env or nearest .env file."""
    val = os.environ.get(name, "").strip()
    if val:
        return val
    candidates: list[Path] = []
    if env_file:
        candidates.append(env_file)
    else:
        for anchor in (Path.cwd(), Path(__file__).resolve().parent):
            for p in (anchor, *anchor.parents):
                env_cand = p / ".env"
                if env_cand not in candidates:
                    candidates.append(env_cand)
    for candidate in candidates:
        parsed = _parse_dotenv_file(candidate)
        if parsed.get(name):
            return parsed[name]
    return ""


def load_api_key(env_file: Path | None = None) -> str:
    """Return FISH_API_KEY from environment variables or workspace .env file."""
    key = load_env_value("FISH_API_KEY", env_file)
    if key:
        return key
    raise RuntimeError(
        "FISH_API_KEY is not set. Set $env:FISH_API_KEY or add FISH_API_KEY=... to .env"
    )


def resolve_reference_id(
    cli_ids: list[str] | str | None,
    *,
    env_file: Path | None = None,
    has_ref_audio: bool = False,
) -> str | list[str] | None:
    """Resolve explicit CLI reference_id, FISH_VOICE_ID, or project default."""
    if cli_ids:
        if isinstance(cli_ids, list):
            if len(cli_ids) == 1 and cli_ids[0].lower() == "none":
                return None
            return cli_ids[0] if len(cli_ids) == 1 else cli_ids
        return None if cli_ids.lower() == "none" else cli_ids
    if has_ref_audio:
        return None
    env_voice = load_env_value("FISH_VOICE_ID", env_file)
    return env_voice or DEFAULT_REFERENCE_ID


def build_tts_payload(
    text: str,
    *,
    audio_format: str = "mp3",
    reference_id: str | list[str] | None = None,
    ref_audio_path: Path | None = None,
    ref_text: str | None = None,
    speed: float = 1.0,
    volume: float = 0.0,
    normalize: bool = True,
) -> dict[str, Any]:
    """Construct the JSON request body for Fish Audio POST /v1/tts."""
    if not text.strip():
        raise ValueError("TTS text cannot be empty.")

    payload: dict[str, Any] = {
        "text": text,
        "format": audio_format,
        "normalize": normalize,
        "prosody": {"speed": speed, "volume": volume},
    }
    if reference_id:
        payload["reference_id"] = reference_id

    if ref_audio_path is not None:
        if not ref_audio_path.is_file():
            raise FileNotFoundError(f"Reference audio not found: {ref_audio_path}")
        if not (ref_text and ref_text.strip()):
            raise ValueError("--ref-text is required when --ref-audio is provided.")
        encoded = base64.b64encode(ref_audio_path.read_bytes()).decode("ascii")
        payload["references"] = [{"audio": encoded, "text": ref_text.strip()}]

    return payload


def _http_request(
    url: str,
    *,
    api_key: str,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    body: bytes | None = None,
    timeout: int = 120,
) -> bytes:
    """Send an authenticated HTTP request and surface clear API error messages."""
    req_headers = {
        "Authorization": f"Bearer {api_key}",
        "User-Agent": "taozhi-shouji-fish-tts/1.0",
    }
    if headers:
        req_headers.update(headers)

    req = urllib.request.Request(url, data=body, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"Fish Audio API HTTP {exc.code}: {detail or exc.reason}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error calling Fish Audio API: {exc.reason}") from exc


def synthesize_tts(
    text: str,
    out_path: Path,
    *,
    api_key: str,
    model: str = "s3-pro",
    audio_format: str = "mp3",
    reference_id: str | list[str] | None = None,
    ref_audio_path: Path | None = None,
    ref_text: str | None = None,
    speed: float = 1.0,
    volume: float = 0.0,
    normalize: bool = True,
    dry_run: bool = False,
) -> Path:
    """Synthesize speech via Fish Audio /v1/tts and write the output audio file."""
    payload = build_tts_payload(
        text,
        audio_format=audio_format,
        reference_id=reference_id,
        ref_audio_path=ref_audio_path,
        ref_text=ref_text,
        speed=speed,
        volume=volume,
        normalize=normalize,
    )
    if dry_run:
        redacted = dict(payload)
        if "references" in redacted:
            redacted["references"] = [{"audio": "<base64-omitted>", "text": redacted["references"][0]["text"]}]
        print(f"[DRY-RUN] POST {TTS_ENDPOINT} (header model={model}) -> {out_path}")
        print(json.dumps(redacted, ensure_ascii=False, indent=2))
        return out_path

    raw_body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    audio_bytes = _http_request(
        TTS_ENDPOINT,
        api_key=api_key,
        method="POST",
        headers={"Content-Type": "application/json", "model": model},
        body=raw_body,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(audio_bytes)
    return out_path


def list_voices(*, api_key: str, search: str = "") -> list[dict[str, Any]]:
    """Fetch voice models from GET /model and optionally filter by title."""
    raw = _http_request(MODELS_ENDPOINT, api_key=api_key, method="GET")
    data = json.loads(raw.decode("utf-8"))
    items = data.get("items", []) if isinstance(data, dict) else []
    if search:
        needle = search.lower()
        items = [m for m in items if needle in str(m.get("title", "")).lower()]
    return items


def _read_text_arg(args: argparse.Namespace) -> str:
    if args.text is not None:
        return args.text
    if args.text_file is not None:
        return Path(args.text_file).read_text(encoding="utf-8")
    raise ValueError("Provide either --text or --text-file.")


def _cmd_tts(args: argparse.Namespace) -> int:
    env_path = Path(args.env_file) if args.env_file else None
    api_key = "" if args.dry_run else load_api_key(env_path)
    text = _read_text_arg(args)
    ref_id = resolve_reference_id(
        args.reference_id,
        env_file=env_path,
        has_ref_audio=bool(args.ref_audio),
    )

    out = synthesize_tts(
        text,
        Path(args.out),
        api_key=api_key,
        model=args.model,
        audio_format=args.format,
        reference_id=ref_id,
        ref_audio_path=Path(args.ref_audio) if args.ref_audio else None,
        ref_text=args.ref_text,
        speed=args.speed,
        volume=args.volume,
        normalize=not args.no_normalize,
        dry_run=args.dry_run,
    )
    if not args.dry_run:
        print(f"Saved audio: {out} ({out.stat().st_size} bytes)")
    return 0


def _cmd_batch(args: argparse.Namespace) -> int:
    env_path = Path(args.env_file) if args.env_file else None
    api_key = "" if args.dry_run else load_api_key(env_path)
    items = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(items, list):
        raise ValueError("Batch input JSON must be a list of {id, text, ...} objects.")

    default_ref = resolve_reference_id(args.reference_id, env_file=env_path)
    out_dir = Path(args.out_dir)
    manifest: list[dict[str, Any]] = []
    for idx, entry in enumerate(items, start=1):
        clip_id = str(entry.get("id") or f"clip_{idx:03d}")
        text = str(entry["text"])
        ext = str(entry.get("format") or args.format)
        clip_path = out_dir / f"{clip_id}.{ext}"
        ref_id = entry.get("reference_id") or default_ref
        speed = float(entry.get("speed", args.speed))
        volume = float(entry.get("volume", args.volume))

        synthesize_tts(
            text,
            clip_path,
            api_key=api_key,
            model=str(entry.get("model") or args.model),
            audio_format=ext,
            reference_id=ref_id,
            speed=speed,
            volume=volume,
            normalize=not args.no_normalize,
            dry_run=args.dry_run,
        )
        manifest.append({"id": clip_id, "text": text, "file": str(clip_path)})

    if not args.dry_run:
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest_path = out_dir / "manifest.json"
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Generated {len(manifest)} clips. Manifest: {manifest_path}")
    return 0


def _cmd_list_voices(args: argparse.Namespace) -> int:
    api_key = load_api_key(Path(args.env_file) if args.env_file else None)
    items = list_voices(api_key=api_key, search=args.search)
    for item in items[: args.limit]:
        vid = item.get("_id") or item.get("id") or ""
        title = item.get("title", "")
        vtype = item.get("type", "")
        print(f"{vid}\t{vtype}\t{title}")
    print(f"Total shown: {min(len(items), args.limit)} / {len(items)}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Fish Audio TTS CLI for 韬知手记 / daily-breakdown-studio")
    parser.add_argument("--env-file", help="Optional path to .env file containing FISH_API_KEY")
    sub = parser.add_subparsers(dest="command", required=True)

    p_tts = sub.add_parser("tts", help="Synthesize a single audio file")
    p_tts.add_argument("--text", help="Text to synthesize")
    p_tts.add_argument("--text-file", help="UTF-8 text file to synthesize")
    p_tts.add_argument("--out", required=True, help="Output audio path (e.g. out/vo.mp3)")
    p_tts.add_argument("--model", default="s3-pro", help="Model header (default: s3-pro)")
    p_tts.add_argument("--format", default="mp3", choices=["mp3", "wav", "pcm", "opus"])
    p_tts.add_argument("--reference-id", action="append", help="Saved Fish Audio voice ID (repeatable)")
    p_tts.add_argument("--ref-audio", help="Local reference audio path for instant cloning")
    p_tts.add_argument("--ref-text", help="Transcript of --ref-audio")
    p_tts.add_argument("--speed", type=float, default=1.0, help="Speech speed (0.5 - 2.0)")
    p_tts.add_argument("--volume", type=float, default=0.0, help="Volume in dB (-20.0 - 20.0)")
    p_tts.add_argument("--no-normalize", action="store_true", help="Disable text normalization")
    p_tts.add_argument("--dry-run", action="store_true", help="Print request payload without calling API")
    p_tts.set_defaults(func=_cmd_tts)

    p_batch = sub.add_parser("batch", help="Batch synthesize clips from a JSON array")
    p_batch.add_argument("--input", required=True, help="JSON file of [{id, text, reference_id?}]")
    p_batch.add_argument("--out-dir", required=True, help="Directory for generated clips")
    p_batch.add_argument("--model", default="s3-pro", help="Default model header")
    p_batch.add_argument("--format", default="mp3", choices=["mp3", "wav", "pcm", "opus"])
    p_batch.add_argument("--reference-id", help="Default voice ID")
    p_batch.add_argument("--speed", type=float, default=1.0)
    p_batch.add_argument("--volume", type=float, default=0.0)
    p_batch.add_argument("--no-normalize", action="store_true")
    p_batch.add_argument("--dry-run", action="store_true")
    p_batch.set_defaults(func=_cmd_batch)

    p_list = sub.add_parser("list-voices", help="List voice models from GET /model")
    p_list.add_argument("--search", default="", help="Case-insensitive substring filter on title")
    p_list.add_argument("--limit", type=int, default=30)
    p_list.set_defaults(func=_cmd_list_voices)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
