#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert an illustrated Markdown article into a self-contained WeChat Official Account HTML file.

Features:
- Pure inline CSS compatible with WeChat Official Account backend rich-text paste.
- Sticky top toolbar with one-click copy for Title, Summary, and full formatted HTML Body.
- Auto-injected "复制这段" buttons on every <section> prompt/template card.
- Click-to-zoom <dialog> image lightbox; all local images embedded as Base64 data URIs.
- Zero external dependencies (Python standard library only).
"""

import argparse
import base64
import html
import mimetypes
import re
import sys
from pathlib import Path
from typing import Optional
from urllib.parse import unquote

# Palette & inline style presets aligned with the WeChat editorial template
STYLES = {
    "h2": 'font-size:20px;line-height:1.55;color:#174d43;margin:36px 0 16px;font-weight:bold',
    "h3": 'font-size:17px;line-height:1.55;color:#174d43;margin:28px 0 12px;font-weight:bold',
    "h4": 'font-size:16px;line-height:1.55;color:#174d43;margin:22px 0 10px;font-weight:bold',
    "p": 'margin:0 0 17px;font-size:17px;line-height:1.95;color:#292f2d',
    "strong": 'color:#16584c',
    "a": 'color:#196657',
    "code": 'background:#f1f6f3;color:#174d43;padding:1px 5px;border-radius:4px;font-family:Consolas,Monaco,monospace;font-size:0.9em',
    "list": 'margin:0 0 18px;padding-left:22px;color:#292f2d;font-size:16px;line-height:1.9',
    "li": 'margin:0 0 8px',
    "callout": 'margin:18px 0;padding:15px 18px;background:#f7f9f8;border-left:3px solid #81a99d;color:#19493e;font-size:16px;line-height:1.85',
    "alt_box": 'margin:0 0 22px;padding:14px 18px;background:#f7f9f8;border-left:3px solid #81a99d;color:#292f2d;font-size:15px;line-height:1.85',
    "section": 'margin:18px 0;padding:15px 18px;background:#f1f6f3;border-left:3px solid #81a99d;color:#19493e',
    "section_label": 'display:block;font-size:14px;margin-bottom:8px',
    "section_p": 'margin:0;font-size:16px;line-height:1.9',
    "img_wrap": 'text-align:center;margin:20px 0 6px',
    "img": 'display:block;margin:auto;width:100%;max-width:100%;height:auto;border-radius:4px',
    "caption": 'text-align:center;color:#667871;font-size:14px;line-height:1.65;margin:6px 0 24px',
    "table": 'width:100%;border-collapse:collapse;margin:20px 0 24px;font-size:14px;line-height:1.65;color:#292f2d',
    "thead_row": 'background:#215b50;color:#ffffff',
    "th": 'padding:10px 8px;border:1px solid #215b50;text-align:left;font-weight:bold;white-space:nowrap',
    "td": 'padding:9px 8px;border:1px solid #dce5de;vertical-align:top',
    "note": 'margin:28px 0 0;padding-top:16px;border-top:1px solid #dce5de;color:#667871;font-size:14px;line-height:1.75',
}

CALLOUT_KEYWORDS = ("实操铁律", "注意", "避坑", "提示", "小贴士", "备选标题", "结构心法")
COPY_SECTION_RULES = (
    ("[copy]", None),
    ("[复制]", None),
    ("[主体", "可直接改写的提示词模板"),
    ("提示词母版", "可直接改写的提示词模板"),
    ("弹窗", "弹窗提示词原文提取"),
    ("强化接触动力学", "提示词原文提取"),
    ("自己研究", "爆款收口话术"),
    ("模板", "可复制模板"),
    ("Prompt", "可复制 Prompt"),
)

PAGE_TEMPLATE = """<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{page_title}</title>
<style>*{{box-sizing:border-box}}body{{background:#f6f5f0;color:#1a3430;margin:0;font:16px/1.8 "Microsoft YaHei",sans-serif}}main{{max-width:750px;margin:auto;background:white;padding:34px clamp(18px,5vw,56px);overflow-wrap:anywhere}}h1{{font-size:clamp(24px,4vw,32px);line-height:1.45}}nav{{display:flex;flex-wrap:wrap;gap:8px;padding:10px 0;background:white;position:sticky;top:0;border-bottom:1px solid #dce5de}}button,nav a{{cursor:pointer;font:14px/1.5 inherit;font-family:inherit;font-size:14px;background:#215b50;color:#fff;border:0;border-radius:6px;text-decoration:none;padding:6px 10px}}button:hover,nav a:hover{{background:#337d69}}small{{color:#8a5a22}}section button{{float:right;padding:3px 10px}}article{{margin-top:26px}}article img{{cursor:zoom-in}}dialog{{border:0;padding:0;background:transparent;max-width:98vw}}dialog::backdrop{{background:#000c}}dialog img{{display:block;max-width:98vw;max-height:90vh;margin:auto}}dialog button{{position:absolute;top:4px;right:4px}}#status{{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#163f38;color:white;padding:10px 16px;border-radius:8px}}#status:empty{{display:none}}</style>
<main><small>公众号标题</small><h1 id="title">{page_title}</h1><small>公众号摘要</small><p id="summary">{page_summary}</p>
<nav><button onclick="copyPart('title')">复制标题</button><button onclick="copyPart('summary')">复制摘要</button><button onclick="copyPart('body')">复制排版正文</button></nav>
<article id="body">
{body_html}
</article></main><dialog id="view"><img alt="放大配图"><button>关闭</button></dialog><div id="status" role="status"></div><script>
const el=id=>document.getElementById(id);
document.querySelectorAll('article section').forEach((sec,i)=>{{let b=document.createElement('button');b.textContent='复制这段';let p=sec.querySelector('p');if(!p)return;p.id='p'+i;b.onclick=()=>copyPart(p.id);sec.prepend(b)}});
const viewer=el('view');document.querySelectorAll('article img').forEach(im=>im.onclick=()=>{{viewer.querySelector('img').src=im.src;viewer.showModal()}});viewer.onclick=()=>viewer.close();
function copyPart(id){{
let t=el(id).cloneNode(true);t.querySelectorAll('button').forEach(b=>b.remove());
let ok=false;
function handler(e){{e.preventDefault();e.clipboardData.setData('text/plain',Array.from(t.children).length&&id==='body'?Array.from(t.children).map(x=>x.tagName==='SECTION'?x.querySelector('p').textContent:x.textContent).join('\\n\\n'):t.textContent);if(id==='body')e.clipboardData.setData('text/html',t.innerHTML);ok=true}}
document.addEventListener('copy',handler);try{{document.execCommand('copy')}}finally{{document.removeEventListener('copy',handler)}}
if(!ok){{let r=document.createRange();r.selectNodeContents(el(id));getSelection().removeAllRanges();getSelection().addRange(r)}}
el('status').textContent=ok?'已复制':'已选中，请按 Ctrl+C 复制';setTimeout(()=>el('status').textContent='',2000)}}
</script>
"""


def strip_md_inline(text: str) -> str:
    """Strip inline Markdown markers for plain-text title/summary generation."""
    s = re.sub(r"`([^`]+)`", r"\1", text)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def inline_md(text: str) -> str:
    """Convert inline Markdown (`code`, [link](url), **bold**, *italic*) to inline-styled HTML."""
    code_tokens: list[str] = []

    def _stash_code(match: re.Match) -> str:
        code_txt = html.escape(match.group(1))
        idx = len(code_tokens)
        code_tokens.append(f'<code style="{STYLES["code"]}">{code_txt}</code>')
        return f"\x00CODE{idx}\x00"

    protected = re.sub(r"`([^`]+)`", _stash_code, text)
    seg = html.escape(protected)
    seg = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: (
            f'<strong style="{STYLES["strong"]}">{m.group(1)}</strong>'
            if m.group(2).startswith("file:///")
            else f'<a style="{STYLES["a"]}" href="{m.group(2)}">{m.group(1)}</a>'
        ),
        seg,
    )
    seg = re.sub(r"\*\*([^*]+)\*\*", rf'<strong style="{STYLES["strong"]}">\1</strong>', seg)
    seg = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", seg)
    for idx, code_html in enumerate(code_tokens):
        seg = seg.replace(f"\x00CODE{idx}\x00", code_html)
    return seg


def resolve_image_path(raw_ref: str, img_root: Path) -> Path:
    """Resolve a Markdown image reference (relative, absolute, or file:// URI) to a local Path."""
    ref = unquote(raw_ref.strip())
    if ref.startswith("file:///"):
        ref = ref[8:]
    candidate = Path(ref)
    if candidate.is_absolute():
        return candidate
    return (img_root / candidate).resolve()


def encode_image_data_uri(img_path: Path) -> str:
    """Encode a local image file as a base64 data URI."""
    if not img_path.exists():
        raise FileNotFoundError(f"Image not found: {img_path}")
    mime, _ = mimetypes.guess_type(str(img_path))
    if not mime:
        ext = img_path.suffix.lower()
        mime = "image/png" if ext == ".png" else "image/jpeg"
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def render_table(header_line: str, row_lines: list[str]) -> str:
    """Render a Markdown table with WeChat-safe inline styles and alternating row backgrounds."""
    headers = [c.strip() for c in header_line.strip("|").split("|")]
    th_html = "".join(f'<th style="{STYLES["th"]}">{inline_md(c)}</th>' for c in headers)
    tr_html = []
    for r_idx, raw_row in enumerate(row_lines):
        cells = [c.strip() for c in raw_row.strip("|").split("|")]
        bg = "#ffffff" if r_idx % 2 == 0 else "#f6f9f7"
        tds = "".join(
            f'<td style="{STYLES["td"]};background:{bg}">{inline_md(c)}</td>' for c in cells
        )
        tr_html.append(f"<tr>{tds}</tr>")
    return (
        f'<table style="{STYLES["table"]}">'
        f'<thead><tr style="{STYLES["thead_row"]}">{th_html}</tr></thead>'
        f'<tbody>{"".join(tr_html)}</tbody></table>'
    )


def render_blockquote(quote_lines: list[str]) -> str:
    """Render a blockquote as either a callout <div> or a copyable <section> card."""
    joined = " ".join(quote_lines).strip()

    # Optional explicit label: **[copy] 标题**：内容 or **标签**：内容
    explicit_copy = re.match(r"^\*\*\[(?:copy|复制)\]\s*([^*]+)\*\*[：:]?\s*(.+)$", joined, re.I)
    if explicit_copy:
        label = strip_md_inline(explicit_copy.group(1))
        body = explicit_copy.group(2).strip()
        return (
            f'<section style="{STYLES["section"]}">'
            f'<strong style="{STYLES["section_label"]}">{html.escape(label)}</strong>'
            f'<p style="{STYLES["section_p"]}">{inline_md(body)}</p></section>'
        )

    for kw in CALLOUT_KEYWORDS:
        if kw in joined:
            return f'<div style="{STYLES["callout"]}">{inline_md(joined)}</div>'

    label = "可复制内容"
    for trigger, custom_label in COPY_SECTION_RULES:
        if trigger in joined:
            if custom_label:
                label = custom_label
            break

    return (
        f'<section style="{STYLES["section"]}">'
        f'<strong style="{STYLES["section_label"]}">{html.escape(label)}</strong>'
        f'<p style="{STYLES["section_p"]}">{inline_md(joined)}</p></section>'
    )


def convert_markdown(
    md_text: str,
    img_root: Path,
    allow_missing_images: bool = False,
) -> dict:
    """Parse Markdown text into extracted title, summary candidate, body HTML, and stats."""
    lines = md_text.splitlines()
    blocks: list[str] = []
    embedded_images: list[str] = []
    missing_images: list[str] = []

    title_text = ""
    summary_text = ""
    first_para_plain = ""

    i = 0
    n = len(lines)
    while i < n:
        raw_line = lines[i].rstrip()
        stripped = raw_line.strip()

        if not stripped or stripped == "---":
            i += 1
            continue

        # Fenced code block -> copyable <section> card
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            i += 1  # consume closing fence
            label = f"可复制片段（{lang}）" if lang else "可复制提示词 / 代码"
            escaped_lines = "<br>".join(html.escape(ln) for ln in code_lines)
            blocks.append(
                f'<section style="{STYLES["section"]}">'
                f'<strong style="{STYLES["section_label"]}">{html.escape(label)}</strong>'
                f'<p style="{STYLES["section_p"]}">{escaped_lines}</p></section>'
            )
            continue

        # H1 -> article title
        if stripped.startswith("# ") and not title_text:
            title_text = strip_md_inline(stripped[2:].strip())
            i += 1
            continue

        # Explicit summary line (> **公众号摘要**：... or **公众号摘要**：...)
        sum_match = re.match(r"^(?:>\s*)?\*\*公众号摘要\*\*[：:]\s*(.+)$", stripped)
        if sum_match and not summary_text:
            summary_text = strip_md_inline(sum_match.group(1))
            i += 1
            continue

        # Alternative titles block at top
        if stripped.startswith("> **备选标题"):
            alt_titles = []
            while i < n and lines[i].strip().startswith(">"):
                alt_titles.append(lines[i].strip().lstrip(">").strip())
                i += 1
            joined_alt = "<br>".join(inline_md(t) for t in alt_titles)
            blocks.append(f'<div style="{STYLES["alt_box"]}">{joined_alt}</div>')
            continue

        # Headings H2 / H3 / H4
        heading_match = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if heading_match:
            level = len(heading_match.group(1))
            tag = f"h{level}"
            blocks.append(f'<{tag} style="{STYLES[tag]}">{inline_md(heading_match.group(2).strip())}</{tag}>')
            i += 1
            continue

        # Image ![alt](path) + optional *caption* line right below
        img_match = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if img_match:
            alt = html.escape(img_match.group(1))
            raw_ref = img_match.group(2)
            if raw_ref.startswith(("http://", "https://", "data:")):
                src_uri = raw_ref
                embedded_images.append(raw_ref)
            else:
                img_path = resolve_image_path(raw_ref, img_root)
                if not img_path.exists():
                    if not allow_missing_images:
                        raise FileNotFoundError(f"Missing image referenced in Markdown: {img_path}")
                    missing_images.append(raw_ref)
                    src_uri = ""
                else:
                    src_uri = encode_image_data_uri(img_path)
                    embedded_images.append(raw_ref)

            if src_uri:
                blocks.append(
                    f'<p style="{STYLES["img_wrap"]}">'
                    f'<img style="{STYLES["img"]}" alt="{alt}" src="{src_uri}"></p>'
                )
            if i + 1 < n and lines[i + 1].strip().startswith("*") and lines[i + 1].strip().endswith("*"):
                cap = lines[i + 1].strip().strip("*")
                blocks.append(f'<p style="{STYLES["caption"]}">{inline_md(cap)}</p>')
                i += 2
            else:
                i += 1
            continue

        # Markdown table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            header_line = stripped
            i += 2
            row_lines = []
            while i < n and lines[i].strip().startswith("|"):
                row_lines.append(lines[i].strip())
                i += 1
            blocks.append(render_table(header_line, row_lines))
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_lines = []
            while i < n and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append(render_blockquote(quote_lines))
            continue

        # Unordered / Ordered list
        if stripped.startswith("- ") or stripped.startswith("* "):
            items = []
            while i < n and (lines[i].strip().startswith("- ") or lines[i].strip().startswith("* ")):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            li_html = "".join(f'<li style="{STYLES["li"]}">{inline_md(item)}</li>' for item in items)
            blocks.append(f'<ul style="{STYLES["list"]}">{li_html}</ul>')
            continue

        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            li_html = "".join(f'<li style="{STYLES["li"]}">{inline_md(item)}</li>' for item in items)
            blocks.append(f'<ol style="{STYLES["list"]}">{li_html}</ol>')
            continue

        # Bottom editorial note (*注：...*)
        if stripped.startswith("*注：") and stripped.endswith("*"):
            blocks.append(f'<p style="{STYLES["note"]}">{inline_md(stripped.strip("*"))}</p>')
            i += 1
            continue

        # Regular paragraph
        para_lines = [stripped]
        i += 1
        while (
            i < n
            and lines[i].strip()
            and not lines[i].strip().startswith(("#", ">", "- ", "* ", "![", "|", "---", "```"))
            and not re.match(r"^\d+\.\s+", lines[i].strip())
        ):
            para_lines.append(lines[i].strip())
            i += 1
        para_text = " ".join(para_lines)
        if not first_para_plain:
            first_para_plain = strip_md_inline(para_text)
        blocks.append(f'<p style="{STYLES["p"]}">{inline_md(para_text)}</p>')

    if not summary_text:
        summary_text = first_para_plain[:120].rstrip("，、； ") + ("…" if len(first_para_plain) > 120 else "")

    return {
        "title": title_text or "未命名公众号文章",
        "summary": summary_text,
        "body_html": "\n".join(blocks),
        "embedded_images": embedded_images,
        "missing_images": missing_images,
    }


def build_html_document(
    md_path: Path,
    out_path: Optional[Path] = None,
    title_override: Optional[str] = None,
    summary_override: Optional[str] = None,
    img_root: Optional[Path] = None,
    allow_missing_images: bool = False,
) -> dict:
    """Convert md_path to a self-contained WeChat HTML file and return build metadata."""
    md_text = md_path.read_text(encoding="utf-8")
    resolved_img_root = (img_root or md_path.parent).resolve()
    parsed = convert_markdown(md_text, resolved_img_root, allow_missing_images=allow_missing_images)

    final_title = title_override.strip() if title_override else parsed["title"]
    final_summary = summary_override.strip() if summary_override else parsed["summary"]

    page_html = PAGE_TEMPLATE.format(
        page_title=html.escape(final_title),
        page_summary=html.escape(final_summary),
        body_html=parsed["body_html"],
    )

    target = out_path or md_path.with_suffix(".html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page_html, encoding="utf-8")

    return {
        "output": target,
        "size_bytes": target.stat().st_size,
        "title": final_title,
        "summary": final_summary,
        "embedded_images": parsed["embedded_images"],
        "missing_images": parsed["missing_images"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="将图文 Markdown 文章一键转为自包含单文件微信公众号排版 HTML（Base64 嵌图 + 一键复制）。"
    )
    parser.add_argument("input_md", help="输入 Markdown 文章路径")
    parser.add_argument("-o", "--output", default=None, help="输出 HTML 路径（默认同目录同名 .html）")
    parser.add_argument("--title", default=None, help="覆盖公众号标题（默认取首个 # 标题）")
    parser.add_argument("--summary", default=None, help="覆盖公众号摘要（默认读取 **公众号摘要** 或正文首段）")
    parser.add_argument("--img-root", default=None, help="相对路径图片的根目录（默认取 Markdown 所在目录）")
    parser.add_argument(
        "--allow-missing-images",
        action="store_true",
        help="遇到缺失图片仅跳过并警告，不中止生成",
    )
    args = parser.parse_args()

    md_path = Path(args.input_md).resolve()
    if not md_path.exists():
        print(f"ERROR: input Markdown not found: {md_path}", file=sys.stderr)
        return 1

    out_path = Path(args.output).resolve() if args.output else None
    img_root = Path(args.img_root).resolve() if args.img_root else None

    result = build_html_document(
        md_path=md_path,
        out_path=out_path,
        title_override=args.title,
        summary_override=args.summary,
        img_root=img_root,
        allow_missing_images=args.allow_missing_images,
    )

    print(f"WROTE: {result['output']} ({result['size_bytes']} bytes)")
    print(f"TITLE: {result['title']}")
    print(f"EMBEDDED_IMAGES: {len(result['embedded_images'])}")
    if result["missing_images"]:
        print(f"MISSING_IMAGES ({len(result['missing_images'])}): {result['missing_images']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
