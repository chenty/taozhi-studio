#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate high-DPI designer kinetic title PNGs, clean AI UI card, Skill badge,
and timestamp-synced ASS subtitles aligned to original 1.mp4 (47.433s, Contact Dynamics).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
OUT_DIR = SCRIPT_DIR / "_overlays"
ASS_OUT = SCRIPT_DIR / "subtitles_contact_dynamics.ass"

FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"

W, H = 1280, 720
SCALE = 2  # 2x supersampling for crisp anti-aliased text & rounded corners


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size * SCALE)


def draw_text_shadow(
    img: Image.Image,
    xy: tuple[int, int],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    anchor: str = "mm",
    stroke_w: int = 3,
    stroke_fill: tuple[int, int, int, int] = (10, 14, 24, 235),
    shadow_offset: tuple[int, int] = (0, 4),
) -> None:
    sx, sy = xy[0] * SCALE, xy[1] * SCALE
    ox, oy = shadow_offset[0] * SCALE, shadow_offset[1] * SCALE
    shadow_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow_layer)
    sd.text((sx + ox, sy + oy), text, font=font, fill=(0, 0, 0, 165), anchor=anchor, stroke_width=stroke_w * SCALE, stroke_fill=(0, 0, 0, 165))
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=3 * SCALE))
    img.alpha_composite(shadow_layer)

    d = ImageDraw.Draw(img)
    d.text((sx, sy), text, font=font, fill=fill, anchor=anchor, stroke_width=stroke_w * SCALE, stroke_fill=stroke_fill)


def make_pill_card(
    filename: str,
    lines: list[tuple[str, int, tuple[int, int, int, int], bool]],
    center_xy: tuple[int, int],
    accent_color: tuple[int, int, int, int] = (56, 189, 248, 255),
    bg_color: tuple[int, int, int, int] = (13, 20, 34, 205),
    pad_x: int = 24,
    pad_y: int = 12,
    border: bool = True,
) -> None:
    """Create a 1280x720 transparent overlay containing a sleek frosted pill card."""
    canvas = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
    probe = ImageDraw.Draw(canvas)

    measured = []
    max_w = 0
    total_h = 0
    line_gap = 6 * SCALE
    for txt, fsize, col, is_bold in lines:
        f = load_font(FONT_BOLD if is_bold else FONT_REG, fsize)
        bbox = probe.textbbox((0, 0), txt, font=f)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        measured.append((txt, f, col, tw, th))
        max_w = max(max_w, tw)
        total_h += th
    total_h += line_gap * max(0, len(measured) - 1)

    bw = max_w + pad_x * 2 * SCALE
    bh = total_h + pad_y * 2 * SCALE
    cx, cy = center_xy[0] * SCALE, center_xy[1] * SCALE
    x0, y0 = cx - bw // 2, cy - bh // 2
    x1, y1 = x0 + bw, y0 + bh

    d = ImageDraw.Draw(canvas)
    radius = 12 * SCALE
    d.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=bg_color)
    if border:
        d.rounded_rectangle([x0, y0, x1, y1], radius=radius, outline=(255, 255, 255, 45), width=1 * SCALE)
        # Sleek left accent bar
        d.rounded_rectangle([x0, y0 + 6 * SCALE, x0 + 5 * SCALE, y1 - 6 * SCALE], radius=3 * SCALE, fill=accent_color)

    cur_y = y0 + pad_y * SCALE
    for txt, f, col, _tw, th in measured:
        d.text((cx, cur_y + th // 2), txt, font=f, fill=col, anchor="mm")
        cur_y += th + line_gap

    out = canvas.resize((W, H), Image.Resampling.LANCZOS)
    out.save(OUT_DIR / filename)


def make_cinema_headline(
    filename: str,
    top_text: str,
    main_text: str,
    sub_text: str,
    center_y: int = 330,
    main_color: tuple[int, int, int, int] = (255, 184, 48, 255),
    accent_color: tuple[int, int, int, int] = (56, 189, 248, 255),
) -> None:
    """Floating borderless cinema typography with subtle gradient scrim behind center."""
    canvas = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
    # Subtle centered radial scrim behind text for clean cinematic contrast
    scrim = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    sd.ellipse([240 * SCALE, (center_y - 125) * SCALE, (W - 240) * SCALE, (center_y + 130) * SCALE], fill=(6, 10, 20, 135))
    scrim = scrim.filter(ImageFilter.GaussianBlur(radius=42 * SCALE))
    canvas.alpha_composite(scrim)

    if top_text:
        draw_text_shadow(canvas, (W // 2, center_y - 54), top_text, load_font(FONT_BOLD, 30), (226, 232, 240, 255))
    draw_text_shadow(canvas, (W // 2, center_y), main_text, load_font(FONT_BOLD, 58), main_color, stroke_w=4)

    # Glowing thin divider line
    d = ImageDraw.Draw(canvas)
    ly = (center_y + 42) * SCALE
    d.rounded_rectangle([(W // 2 - 150) * SCALE, ly, (W // 2 + 150) * SCALE, ly + 3 * SCALE], radius=2 * SCALE, fill=accent_color)

    if sub_text:
        draw_text_shadow(canvas, (W // 2, center_y + 72), sub_text, load_font(FONT_BOLD, 28), (248, 250, 252, 255))

    canvas.resize((W, H), Image.Resampling.LANCZOS).save(OUT_DIR / filename)


def make_ui_prompt_card() -> None:
    """Crisp dark frosted AI tool prompt popup synchronized to 1.mp4 Contact Dynamics / Lighting Interaction."""
    canvas = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
    cw, ch = 900 * SCALE, 430 * SCALE
    x0 = (W * SCALE - cw) // 2
    y0 = (H * SCALE - ch) // 2 - 16 * SCALE
    x1, y1 = x0 + cw, y0 + ch

    # Drop shadow
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 8 * SCALE, x1, y1 + 12 * SCALE], radius=22 * SCALE, fill=(0, 0, 0, 185))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=14 * SCALE))
    canvas.alpha_composite(sh)

    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([x0, y0, x1, y1], radius=20 * SCALE, fill=(24, 26, 32, 240))
    d.rounded_rectangle([x0, y0, x1, y1], radius=20 * SCALE, outline=(255, 255, 255, 55), width=2 * SCALE)

    pad = 24 * SCALE
    d.rounded_rectangle(
        [x0 + pad, y0 + pad, x1 - pad, y1 - 86 * SCALE],
        radius=14 * SCALE,
        fill=(32, 35, 43, 230),
        outline=(255, 255, 255, 32),
        width=1 * SCALE,
    )

    prompt_lines = [
        ("强化", (248, 250, 252, 255), False),
        ("接触动力学、环境反馈", (255, 184, 48, 255), True),
        ("。所有物体运动遵循合理的物理因果关系，", (248, 250, 252, 255), False),
    ]
    body_lines = [
        "接触瞬间产生符合受力方向、质量、速度及材质特性的动量传递、反作用力、",
        "惯性反馈与次级运动。所有有效光源遵循光照一致性，根据光源位置、强度、",
        "颜色及物体遮挡关系，实时产生直接照明、动态阴影、材质反射与颜色溢出，",
        "保持时序一致性和空间连续性，确保物理反馈、光照变化与主体动作准确同步，",
        "形成真实自然的环境交互……",
    ]
    f_reg = load_font(FONT_REG, 22)
    f_bold = load_font(FONT_BOLD, 22)

    tx = x0 + pad + 24 * SCALE
    ty = y0 + pad + 26 * SCALE
    cur_x = tx
    for seg, col, is_b in prompt_lines:
        f = f_bold if is_b else f_reg
        d.text((cur_x, ty), seg, font=f, fill=col, anchor="lt")
        bbox = d.textbbox((0, 0), seg, font=f)
        cur_x += bbox[2] - bbox[0]

    for idx, line in enumerate(body_lines):
        ly = ty + (idx + 1) * 44 * SCALE
        d.text((tx, ly), line, font=f_reg, fill=(226, 232, 240, 255), anchor="lt")

    # Scrollbar track & thumb
    sb_x = x1 - pad - 14 * SCALE
    d.rounded_rectangle([sb_x, y0 + pad + 20 * SCALE, sb_x + 6 * SCALE, y1 - 106 * SCALE], radius=3 * SCALE, fill=(65, 70, 82, 180))
    d.rounded_rectangle([sb_x, y0 + pad + 28 * SCALE, sb_x + 6 * SCALE, y0 + pad + 185 * SCALE], radius=3 * SCALE, fill=(148, 163, 184, 220))

    # Bottom toolbar matching 1.mp4 UI: + | Skill | 模板 | 设置 | [手动] | [Send Blue Circle]
    bar_y = y1 - 44 * SCALE
    f_btn = load_font(FONT_REG, 19)
    d.text((x0 + 48 * SCALE, bar_y), "+      Skill      模板      设置", font=f_btn, fill=(180, 188, 200, 255), anchor="lm")

    mx0, mx1 = x1 - 210 * SCALE, x1 - 102 * SCALE
    d.rounded_rectangle([mx0, bar_y - 20 * SCALE, mx1, bar_y + 20 * SCALE], radius=18 * SCALE, fill=(48, 52, 62, 240), outline=(255, 255, 255, 35), width=1 * SCALE)
    d.text(((mx0 + mx1) // 2 - 10 * SCALE, bar_y), "手动", font=f_btn, fill=(226, 232, 240, 255), anchor="mm")
    cx_v = (mx0 + mx1) // 2 + 22 * SCALE
    d.line([(cx_v - 5 * SCALE, bar_y - 2 * SCALE), (cx_v, bar_y + 3 * SCALE), (cx_v + 5 * SCALE, bar_y - 2 * SCALE)], fill=(203, 213, 225, 255), width=2 * SCALE)

    sx_c = x1 - 56 * SCALE
    r = 22 * SCALE
    d.ellipse([sx_c - r, bar_y - r, sx_c + r, bar_y + r], fill=(43, 128, 246, 255))
    d.polygon(
        [(sx_c - 8 * SCALE, bar_y + 2 * SCALE), (sx_c + 10 * SCALE, bar_y - 8 * SCALE), (sx_c + 2 * SCALE, bar_y + 10 * SCALE)],
        fill=(255, 255, 255, 255),
    )

    canvas.resize((W, H), Image.Resampling.LANCZOS).save(OUT_DIR / "ui_card_cd.png")


def make_skill_card() -> None:
    """Crisp white document badge + purple M icon + '特效SKILL' matching 1.mp4 aesthetic."""
    canvas = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
    bx0, by0 = 38 * SCALE, 455 * SCALE
    bw, bh = 166 * SCALE, 196 * SCALE
    bx1, by1 = bx0 + bw, by0 + bh

    # Card shadow
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([bx0, by0 + 4 * SCALE, bx1, by1 + 6 * SCALE], radius=16 * SCALE, fill=(0, 0, 0, 140))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=8 * SCALE))
    canvas.alpha_composite(sh)

    d = ImageDraw.Draw(canvas)
    # White rounded square card
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=14 * SCALE, fill=(252, 253, 255, 250))

    # Inner document page outline
    px0, py0 = bx0 + 38 * SCALE, by0 + 18 * SCALE
    px1, py1 = bx1 - 24 * SCALE, by1 - 44 * SCALE
    d.rounded_rectangle([px0, py0, px1, py1], radius=8 * SCALE, outline=(100, 116, 139, 220), width=3 * SCALE, fill=(248, 250, 252, 255))
    # Grey placeholder lines inside doc
    d.rounded_rectangle([px0 + 44 * SCALE, py0 + 78 * SCALE, px1 - 14 * SCALE, py0 + 88 * SCALE], radius=4 * SCALE, fill=(203, 213, 225, 255))
    d.rounded_rectangle([px0 + 44 * SCALE, py0 + 98 * SCALE, px1 - 22 * SCALE, py0 + 108 * SCALE], radius=4 * SCALE, fill=(203, 213, 225, 255))

    # Purple rounded M square overlapping left side of document
    mx0, my0 = bx0 + 18 * SCALE, by0 + 52 * SCALE
    ms = 68 * SCALE
    d.rounded_rectangle([mx0, my0, mx0 + ms, my0 + ms], radius=12 * SCALE, fill=(124, 58, 237, 255))
    d.text((mx0 + ms // 2, my0 + ms // 2), "M", font=load_font(FONT_BOLD, 34), fill=(255, 255, 255, 255), anchor="mm")

    # Label below
    d.text(((bx0 + bx1) // 2, by1 - 22 * SCALE), "特效SKILL", font=load_font(FONT_BOLD, 18), fill=(30, 41, 59, 255), anchor="mm")

    canvas.resize((W, H), Image.Resampling.LANCZOS).save(OUT_DIR / "skill_card.png")


def write_clean_ass() -> None:
    """Clean bottom-third subtitles strictly aligned to 1.mp4 (47.433s) Contact Dynamics cues."""
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: SubMain,Microsoft YaHei,36,&H00FFFFFF,&H0000FFFF,&H00120D08,&H96000000,-1,0,0,0,100,100,1,0,1,2.6,1.5,2,48,48,38,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = [
        ("0:00:00.15", "0:00:03.45", "一天拆解一个提示词，今天是 {\\c&H30B8FF&}Contact Dynamics（接触动力学）{\\c&HFFFFFF&}"),
        ("0:00:03.55", "0:00:06.35", "为什么别人做的 AI 视频，光影真实，撞击感强"),
        ("0:00:06.40", "0:00:08.45", "你一做，{\\c&H30B8FF&}人物却像漂浮在空气里{\\c&HFFFFFF&}"),
        ("0:00:08.55", "0:00:11.40", "核心差距就在于这个 {\\c&HF8BD38&}Contact Dynamics（接触动力学）{\\c&HFFFFFF&}"),
        ("0:00:11.45", "0:00:17.20", "它可以根据物体的接触点、受力方向和运动惯性，{\\c&HF8BD38&}让碰撞产生合理的反作用力、形变和环境反馈{\\c&HFFFFFF&}"),
        ("0:00:17.25", "0:00:22.30", "AI 视频中的人物动作、打斗碰撞、物体交互、光影变化等，都靠这个提升画面真实感"),
        ("0:00:22.35", "0:00:23.45", "提示词这么写："),
        ("0:00:23.50", "0:00:30.25", "强化 {\\c&HF8BD38&}Contact Dynamics{\\c&HFFFFFF&}，根据接触点与受力方向，生成动量传递、惯性反馈及次级运动"),
        ("0:00:30.30", "0:00:33.40", "确保物理反馈与光照变化{\\c&H30B8FF&}和主体动作同步{\\c&HFFFFFF&}"),
        ("0:00:33.45", "0:00:39.00", "再加上 {\\c&HF8BD38&}Lighting Interaction（动态光源交互）{\\c&HFFFFFF&}，让光源实时影响受光、反射与动态阴影"),
        ("0:00:39.05", "0:00:41.45", "确保画面里的光{\\c&H30B8FF&}真正影响周围环境{\\c&HFFFFFF&}"),
        ("0:00:41.50", "0:00:44.15", "别再只写真实的打击感，或者炫酷的光影效果"),
        ("0:00:44.20", "0:00:47.35", "我已经把这个整理成 {\\c&HF8BD38&}Skill{\\c&HFFFFFF&} 了，{\\c&H30B8FF&}345{\\c&HFFFFFF&}，自己研究"),
    ]
    lines = [
        f"Dialogue: 0,{s},{e},SubMain,,0,0,0,,{{\\fad(120,120)}}{txt}"
        for s, e, txt in events
    ]
    ASS_OUT.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    CYAN = (56, 189, 248, 255)
    GOLD = (255, 184, 48, 255)
    WHITE = (248, 250, 252, 255)
    CORAL = (248, 113, 113, 255)

    # 1. Opening cinema title (0.15-1.50s) & Topic tag (1.55-3.45s)
    make_cinema_headline("title_open.png", "AI FILMMAKING", "一天拆解一个提示词", "SHOT-BY-SHOT BREAKDOWN", center_y=275, main_color=WHITE, accent_color=GOLD)
    make_cinema_headline("tag_topic.png", "TODAY'S TECHNIQUE", "Contact Dynamics", "接 触 动 力 学", center_y=295, main_color=CYAN, accent_color=GOLD)

    # 2. Pro vs Pain badges (3.60-8.45s)
    make_pill_card("tag_pro.png", [("光影真实 · 撞击感强", 24, CYAN, True)], center_xy=(1040, 120), accent_color=CYAN)
    make_pill_card("tag_pain.png", [("缺少反作用力 · 人物像漂浮在空气里", 26, GOLD, True)], center_xy=(640, 235), accent_color=CORAL, bg_color=(24, 14, 18, 215))

    # 3. Orbital turning point (8.60-11.40s)
    make_cinema_headline("turn_gap.png", "核心差距在于", "Contact Dynamics", "接 触 动 力 学", center_y=340, main_color=GOLD, accent_color=CYAN)

    # 4. Contact Dynamics mechanism pills (11.45-18.80s)
    make_pill_card("mech_1.png", [("01 · 接触点", 24, GOLD, True), ("受力方向 · 运动惯性", 16, WHITE, False)], center_xy=(260, 175), accent_color=GOLD)
    make_pill_card("mech_2.png", [("02 · 反作用力", 24, CYAN, True), ("形变 · 环境反馈", 16, WHITE, False)], center_xy=(640, 175), accent_color=CYAN)
    make_pill_card("mech_3.png", [("03 · 动作表现", 24, GOLD, True), ("AI 视频画面真实感", 16, WHITE, False)], center_xy=(1020, 175), accent_color=GOLD)

    # 5. Evidence trio (18.90-22.30s) & UI Prompt Popup (23.60-26.30s)
    make_pill_card("tag_trio_cd.png", [("打斗碰撞  ·  物体交互  ·  光影变化", 25, GOLD, True)], center_xy=(640, 120), accent_color=CYAN)
    make_ui_prompt_card()

    # 6. Dual core engine pills (26.45-41.45s)
    make_pill_card("tag_cd_detail.png", [("Contact Dynamics", 23, GOLD, True), ("动量传递 · 惯性反馈 · 次级运动", 17, WHITE, False)], center_xy=(300, 118), accent_color=GOLD)
    make_pill_card("tag_li_detail.png", [("Lighting Interaction", 23, CYAN, True), ("受光 · 反射 · 动态阴影", 17, WHITE, False)], center_xy=(975, 118), accent_color=CYAN)

    # 7. Bottom-left M Skill Card & CTA 345 (44.20-47.433s)
    make_skill_card()
    make_pill_card(
        "cta_345.png",
        [("345", 44, GOLD, True), ("评论区扣口令 · 自己研究", 17, WHITE, False)],
        center_xy=(350, 553),
        accent_color=(124, 58, 237, 255),
        bg_color=(15, 18, 30, 225),
    )

    write_clean_ass()
    print(f"GENERATED {len(list(OUT_DIR.glob('*.png')))} PNG overlays + {ASS_OUT.name}")


if __name__ == "__main__":
    main()
