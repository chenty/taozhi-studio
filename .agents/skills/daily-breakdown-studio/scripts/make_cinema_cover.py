#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""High-contrast theatrical WeChat cover generator (2.35:1 + 1:1 + seamless merge).

Generates three aligned PNG assets from a text-free keyframe/illustration:
  - 01-封面大图-2.35x1.png   (default 1920x817 on 1920px-wide input)
  - 02-封面缩略图-1x1.png    (matched height square crop for share cards)
  - 03-合并-横排.png         (seamless horizontal join for visual inspection)

Uses a localized dark obsidian scrim in the text zone plus dual-tone white/gold
bold typography with 2px dark stroke, layered drop shadow, and glowing accent bar.
"""

import argparse
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\msyh.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\simsun.ttc",
]


def resolve_font(explicit: str | None) -> str:
    if explicit:
        if not os.path.exists(explicit):
            sys.exit(f"ERROR: font file not found: {explicit}")
        return explicit
    for cand in FONT_CANDIDATES:
        if os.path.exists(cand):
            return cand
    sys.exit("ERROR: no CJK font found; pass --font <path/to/font.ttc>")


def apply_dark_top_left_scrim(
    img: Image.Image, max_alpha: int = 235, y_fade: float = 0.52, x_fade: float = 0.60
) -> Image.Image:
    """Darken only the upper-left text zone while keeping the subject and VFX highlights crisp."""
    arr = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, w, _ = arr.shape
    ys = np.linspace(0.0, 1.0, h)[:, None]
    xs = np.linspace(0.0, 1.0, w)[None, :]

    wy = np.clip(1.0 - ys / max(0.05, y_fade), 0.0, 1.0) ** 1.45
    wx = np.clip(1.0 - np.maximum(0.0, xs - 0.25) / max(0.05, x_fade - 0.25), 0.0, 1.0) ** 1.35
    alpha = (max_alpha / 255.0) * wy * wx

    scrim_color = np.array([10.0, 13.0, 22.0], dtype=np.float32)
    out = arr * (1.0 - alpha[:, :, None]) + scrim_color * alpha[:, :, None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def apply_dark_top_scrim(
    img: Image.Image, max_alpha: int = 240, y_fade: float = 0.42
) -> Image.Image:
    """Darken top band of the 1:1 thumbnail without dimming the subject's face below."""
    arr = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, _, _ = arr.shape
    ys = np.linspace(0.0, 1.0, h)[:, None]
    wy = np.clip(1.0 - ys / max(0.05, y_fade), 0.0, 1.0) ** 1.4
    alpha = (max_alpha / 255.0) * wy

    scrim_color = np.array([10.0, 13.0, 22.0], dtype=np.float32)
    out = arr * (1.0 - alpha[:, :, None]) + scrim_color * alpha[:, :, None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def draw_shadowed_text(
    canvas: Image.Image,
    pos: tuple[int, int],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    offset: tuple[int, int] = (0, 4),
    blur: int = 8,
) -> Image.Image:
    x, y = pos
    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(overlay)
    sd.text((x + offset[0], y + offset[1]), text, font=font, fill=(0, 0, 0, 235))
    overlay = overlay.filter(ImageFilter.GaussianBlur(blur))

    combined = Image.alpha_composite(canvas.convert("RGBA"), overlay)
    td = ImageDraw.Draw(combined)
    td.text((x, y), text, font=font, fill=fill, stroke_width=2, stroke_fill=(8, 10, 16, 225))
    return combined.convert("RGB")


def draw_glow_bar(canvas: Image.Image, x0: int, y: int, width: int, height: int = 4) -> Image.Image:
    glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([x0 - 4, y - 4, x0 + width + 4, y + height + 4], radius=4, fill=(255, 90, 28, 180))
    glow = glow.filter(ImageFilter.GaussianBlur(6))
    combined = Image.alpha_composite(canvas.convert("RGBA"), glow)
    cd = ImageDraw.Draw(combined)
    cd.rounded_rectangle([x0, y, x0 + width, y + height], radius=2, fill=(255, 135, 45, 255))
    return combined.convert("RGB")


def draw_stack(
    canvas: Image.Image,
    font_path: str,
    kicker: str,
    title_p1: str,
    title_p2: str,
    subtitle: str,
    x: int,
    y_top: int,
    col_sz: int,
    title_sz: int,
    sub_sz: int,
    bar_w: int,
) -> Image.Image:
    f_col = ImageFont.truetype(font_path, col_sz)
    f_big = ImageFont.truetype(font_path, title_sz)
    f_sub = ImageFont.truetype(font_path, sub_sz)
    probe = ImageDraw.Draw(canvas)

    cur_y = y_top
    if kicker:
        cb = probe.textbbox((x, cur_y), kicker, font=f_col)
        canvas = draw_shadowed_text(canvas, (x, cur_y), kicker, f_col, fill=(255, 188, 66, 255), offset=(0, 2), blur=4)
        cur_y = cb[3] + 14

    p1_box = probe.textbbox((x, cur_y), title_p1, font=f_big)
    p1_w = p1_box[2] - p1_box[0]
    canvas = draw_shadowed_text(canvas, (x, cur_y), title_p1, f_big, fill=(255, 255, 255, 255), offset=(0, 5), blur=10)
    if title_p2:
        canvas = draw_shadowed_text(
            canvas, (x + p1_w + 2, cur_y), title_p2, f_big, fill=(255, 184, 46, 255), offset=(0, 5), blur=10
        )

    tb = probe.textbbox((x, cur_y), title_p1 + title_p2, font=f_big)
    ly = tb[3] + 20
    canvas = draw_glow_bar(canvas, x, ly, bar_w, height=4)

    if subtitle:
        sy = ly + 18
        canvas = draw_shadowed_text(canvas, (x, sy), subtitle, f_sub, fill=(242, 246, 252, 255), offset=(0, 3), blur=6)
    return canvas


def crop_main_banner(art: Image.Image, ratio: float, crop_top: int) -> tuple[Image.Image, int]:
    w, h = art.size
    target_h = min(h, int(round(w / ratio)))
    top = max(0, min(crop_top, h - target_h))
    return art.crop((0, top, w, top + target_h)), top


def crop_square_thumb(art: Image.Image, side: int, center_x: float, center_y: float, top_bias: int) -> Image.Image:
    w, h = art.size
    win = min(w, h, side)
    cx = int(round(w * max(0.0, min(1.0, center_x))))
    x0 = max(0, min(cx - win // 2, w - win))
    cy = int(round(h * max(0.0, min(1.0, center_y))))
    y0 = max(top_bias, min(cy - win // 2, h - win))
    y0 = max(0, min(y0, h - win))
    cropped = art.crop((x0, y0, x0 + win, y0 + win))
    if cropped.size != (side, side):
        cropped = cropped.resize((side, side), Image.LANCZOS)
    return cropped


def main() -> int:
    ap = argparse.ArgumentParser(description="高对比度电影感公众号封面三件套生成器（2.35:1 + 1:1 + 无缝横排）")
    ap.add_argument("--art", required=True, help="无文字底图路径")
    ap.add_argument("--kicker", default="一天拆解一个", help="栏目角标（可传空字符串省略）")
    ap.add_argument("--title-p1", required=True, help="主标题前半段（纯白高对比）")
    ap.add_argument("--title-p2", default="", help="主标题后半段（炽金强调色，可选）")
    ap.add_argument("--subtitle", default="", help="副标题")
    ap.add_argument("--outdir", default=".", help="输出目录")
    ap.add_argument("--font", default=None, help="字体路径（默认自动匹配微软雅黑粗体/黑体）")
    ap.add_argument("--ratio", type=float, default=2.35, help="大图宽高比（默认 2.35）")
    ap.add_argument("--overlay-crop-top", type=int, default=85, help="大图垂直裁切顶部起点（px）")
    ap.add_argument("--thumb-center-x", type=float, default=0.50, help="1:1缩略图裁切中心 X 比例（0-1）")
    ap.add_argument("--thumb-center-y", type=float, default=0.52, help="1:1缩略图裁切中心 Y 比例（0-1）")
    ap.add_argument("--scrim-y-fade", type=float, default=0.52, help="大图暗调遮罩垂直渐隐范围（0-1）")
    ap.add_argument("--scrim-x-fade", type=float, default=0.60, help="大图暗调遮罩水平渐隐范围（0-1）")
    ap.add_argument("--thumb-y-fade", type=float, default=0.42, help="缩略图暗调遮罩垂直渐隐范围（0-1）")
    ap.add_argument("--title-size", type=int, default=96, help="大图主标题字号")
    ap.add_argument("--thumb-title-size", type=int, default=70, help="缩略图主标题字号")
    ap.add_argument("--gap", type=int, default=0, help="合并图横向间隙（默认 0 无缝拼接）")
    args = ap.parse_args()

    if not os.path.exists(args.art):
        sys.exit(f"ERROR: base image not found: {args.art}")

    font_path = resolve_font(args.font)
    os.makedirs(args.outdir, exist_ok=True)
    art = Image.open(args.art).convert("RGB")

    # 1. 2.35:1 Main Banner
    main_crop, used_top = crop_main_banner(art, args.ratio, args.overlay_crop_top)
    main_scrim = apply_dark_top_left_scrim(main_crop, max_alpha=235, y_fade=args.scrim_y_fade, x_fade=args.scrim_x_fade)
    main_final = draw_stack(
        main_scrim, font_path, args.kicker, args.title_p1, args.title_p2, args.subtitle,
        x=76, y_top=54, col_sz=28, title_sz=args.title_size, sub_sz=30, bar_w=160,
    )
    p1 = os.path.join(args.outdir, "01-封面大图-2.35x1.png")
    main_final.save(p1, optimize=True)

    # 2. 1:1 Thumbnail matched to main banner height for seamless horizontal merge
    thumb_side = main_final.height
    thumb_crop = crop_square_thumb(art, thumb_side, args.thumb_center_x, args.thumb_center_y, used_top)
    thumb_scrim = apply_dark_top_scrim(thumb_crop, max_alpha=240, y_fade=args.thumb_y_fade)
    thumb_final = draw_stack(
        thumb_scrim, font_path, args.kicker, args.title_p1, args.title_p2, args.subtitle,
        x=48, y_top=28, col_sz=24, title_sz=args.thumb_title_size, sub_sz=25, bar_w=120,
    )
    p2 = os.path.join(args.outdir, "02-封面缩略图-1x1.png")
    thumb_final.save(p2, optimize=True)

    # 3. Seamless Horizontal Merge
    merged_w = main_final.width + args.gap + thumb_final.width
    merged = Image.new("RGB", (merged_w, main_final.height), (10, 13, 22))
    merged.paste(main_final, (0, 0))
    merged.paste(thumb_final, (main_final.width + args.gap, 0))
    p3 = os.path.join(args.outdir, "03-合并-横排.png")
    merged.save(p3, optimize=True)

    print(f"FONT: {font_path}")
    print(f"OK 01: {main_final.size} -> {p1}")
    print(f"OK 02: {thumb_final.size} -> {p2}")
    print(f"OK 03: {merged.size} -> {p3}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
