#!/usr/bin/env python3
"""Exam-grade two-pass PDF study guide builder, auditor, and <5 MB Ghostscript compressor."""

from __future__ import annotations

import base64
import html
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Callable

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = SKILL_DIR / "assets"
FONT_DIR = ASSETS_DIR / "fonts"
KATEX_DIR = ASSETS_DIR / "katex"
KATEX_FONT_DIR = KATEX_DIR / "fonts"

BADGE_THEMES: dict[str, tuple[str, str, str, str, str]] = {
    "amber":  ("#b45309", "#fef3c7", "#fffbeb", "#fde68a", "#d97706"),
    "purple": ("#6d28d9", "#ede9fe", "#f8f5ff", "#ddd6fe", "#7c3aed"),
    "green":  ("#047857", "#d1fae5", "#f3faf7", "#a7f3d0", "#059669"),
    "blue":   ("#1d4ed8", "#dbeafe", "#f2f6ff", "#bfdbfe", "#2563eb"),
    "teal":   ("#0f766e", "#ccfbf1", "#f2fbfa", "#99f6e4", "#0d9488"),
}

BASE_EXAM_CSS = r"""
@page {
  size: A4 portrait;
  margin: 12mm 12.5mm 13mm 12.5mm;
  @top-left { content: ""; }
  @top-right {
    content: string(doc-title);
    font-family: "League Spartan", sans-serif;
    font-size: 7.4pt;
    color: #64748b;
  }
  @bottom-left { content: ""; }
  @bottom-center {
    content: "Page " counter(page) " of " counter(pages);
    font-family: "League Spartan", sans-serif;
    font-size: 7.6pt;
    color: #64748b;
  }
  @bottom-right { content: ""; }
}

@page landscape_page {
  size: A4 landscape;
  margin: 5.5mm 6.5mm 6.5mm 6.5mm;
  @top-left { content: ""; }
  @top-right {
    content: string(doc-title);
    font-family: "League Spartan", sans-serif;
    font-size: 7.2pt;
    color: #64748b;
  }
  @bottom-left { content: ""; }
  @bottom-center {
    content: "Page " counter(page) " of " counter(pages);
    font-family: "League Spartan", sans-serif;
    font-size: 7.4pt;
    color: #64748b;
  }
  @bottom-right { content: ""; }
}

* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

body {
  margin: 0;
  padding: 0;
  font-family: "League Spartan", "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 9.7pt;
  line-height: 1.38;
  color: #0f172a;
}

.doc-title-marker {
  string-set: doc-title attr(data-title);
  height: 0;
  overflow: hidden;
}

section.text-page {
  break-before: page;
  page-break-before: always;
}

section.first-section {
  break-before: auto;
  page-break-before: auto;
}

section.landscape-table-page {
  page: landscape_page;
  break-before: page;
  page-break-before: always;
  width: 100%;
}

.part-banner {
  background: linear-gradient(135deg, #1e3a8a 0%, #0f766e 100%);
  color: #ffffff;
  padding: 10pt 14pt;
  border-radius: 5pt;
  margin-bottom: 10pt;
}

.part-kicker {
  margin: 0 0 3pt 0;
  font-size: 7.8pt;
  font-weight: 700;
  letter-spacing: 0.7pt;
  text-transform: uppercase;
  color: #99f6e4;
}

h1 { font-size: 15pt; font-weight: 700; margin: 0 0 6pt 0; color: #0f172a; line-height: 1.2; }
h2 { font-size: 13pt; font-weight: 700; margin: 10pt 0 5pt 0; color: #1e3a8a; border-bottom: 1pt solid #dbeafe; padding-bottom: 2pt; page-break-after: avoid; }
h3 { font-size: 11.4pt; font-weight: 700; margin: 8pt 0 4pt 0; color: #0f766e; page-break-after: avoid; }
h4 { font-size: 10.3pt; font-weight: 700; margin: 6pt 0 3pt 0; color: #334155; page-break-after: avoid; }

p {
  margin: 0 0 6pt 0;
  text-align: justify;
  hyphens: auto;
}

ul, ol {
  margin: 0 0 6pt 0;
  padding-left: 16pt;
}
li { margin-bottom: 3pt; text-align: justify; }

.badge-box-wrap {
  margin: 8pt 0 10pt 0;
  break-inside: avoid;
  page-break-inside: avoid;
}

.badge-hdr {
  display: flex;
  align-items: center;
  gap: 6pt;
  margin-bottom: 3pt;
}

.badge-pill {
  font-size: 7.0pt;
  font-weight: 700;
  letter-spacing: 0.5pt;
  padding: 1.8pt 6pt;
  border-radius: 3pt;
  text-transform: uppercase;
  white-space: nowrap;
}

.badge-title {
  font-size: 9.8pt;
  font-weight: 700;
  line-height: 1.2;
}

.badge-body {
  border: 0.8pt solid;
  border-left-width: 3pt;
  border-radius: 4pt;
  padding: 7pt 9.5pt;
  font-size: 9.2pt;
  line-height: 1.35;
}

.badge-body p:last-child, .badge-body ul:last-child, .badge-body ol:last-child {
  margin-bottom: 0;
}

.fig-wrap, .exam-fig-wrap {
  width: 100%;
  margin: 7pt 0 9pt 0;
  border: 0.7pt solid #cbd5e1;
  border-radius: 4pt;
  padding: 5pt;
  background: #ffffff;
  break-inside: avoid;
  page-break-inside: avoid;
}

.fig-wrap img, .fig-wrap svg, .exam-fig-wrap img, .exam-fig-wrap svg {
  display: block;
  width: 100%;
  height: auto;
}

.fig-cap {
  font-size: 8.2pt;
  color: #475569;
  text-align: center;
  margin-top: 4pt;
  font-style: italic;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 6pt 0 9pt 0;
  font-size: 8.6pt;
  line-height: 1.28;
}

thead { display: table-header-group; }
tr { break-inside: avoid; page-break-inside: avoid; }

th {
  background: #1e3a8a;
  color: #ffffff;
  font-weight: 700;
  padding: 4.5pt 6pt;
  border: 0.6pt solid #1e40af;
  text-align: left;
}

td {
  padding: 4pt 6pt;
  border: 0.6pt solid #cbd5e1;
  vertical-align: top;
  text-align: left;
}

tbody tr:nth-child(even) td { background: #f8fafc; }

table.toc-table th { font-size: 9.4pt; padding: 5.5pt 8pt; }
table.toc-table td { font-size: 9.4pt; padding: 5.5pt 8pt; }
table.toc-table td:first-child { font-weight: 700; color: #1e3a8a; width: 15%; }
table.toc-table td:last-child { font-weight: 700; text-align: center; width: 12%; }
"""


def _b64_file(path: Path, mime: str) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


def img_uri(path: Path) -> str:
    """Convert PNG, JPG, JPEG, WEBP, or SVG file into a self-contained data URI."""
    ext = path.suffix.lower()
    mime_map = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
        ".svg": "image/svg+xml",
    }
    return _b64_file(path, mime_map.get(ext, "image/png"))


def build_league_spartan_css(font_dir: Path = FONT_DIR) -> str:
    """Generate embedded @font-face declarations for all bundled League Spartan weights."""
    weights = [
        ("LeagueSpartan-ExtraLight.otf", 200),
        ("LeagueSpartan-Light.otf", 300),
        ("LeagueSpartan-Regular.otf", 400),
        ("LeagueSpartan-Medium.otf", 500),
        ("LeagueSpartan-SemiBold.otf", 600),
        ("LeagueSpartan-Bold.otf", 700),
        ("LeagueSpartan-ExtraBold.otf", 800),
        ("LeagueSpartan-Black.otf", 900),
    ]
    rules = []
    for fname, weight in weights:
        fpath = font_dir / fname
        if not fpath.exists():
            raise FileNotFoundError(f"Missing bundled font: {fpath}")
        uri = _b64_file(fpath, "font/opentype")
        rules.append(
            f"@font-face {{\n"
            f"  font-family: 'League Spartan';\n"
            f"  src: url('{uri}') format('opentype');\n"
            f"  font-weight: {weight};\n"
            f"  font-style: normal;\n"
            f"}}"
        )
    return "\n".join(rules)


def build_offline_katex(
    katex_dir: Path = KATEX_DIR,
    katex_font_dir: Path = KATEX_FONT_DIR,
) -> tuple[str, str, str]:
    """Return CSS (with inlined .woff2 fonts), katex.min.js, and auto-render.js."""
    css_raw = (katex_dir / "katex.min.css").read_text(encoding="utf-8")

    def repl_font(match: re.Match[str]) -> str:
        fname = Path(match.group(1)).name
        if fname.endswith(".woff2"):
            fpath = katex_font_dir / fname
            if fpath.exists():
                return f"url('{_b64_file(fpath, 'font/woff2')}')"
        return "url('')"

    css_inlined = re.sub(r"url\(([^)]+)\)", repl_font, css_raw)
    katex_js = (katex_dir / "katex.min.js").read_text(encoding="utf-8")
    auto_render_js = (katex_dir / "auto-render.js").read_text(encoding="utf-8")
    return css_inlined, katex_js, auto_render_js


def find_headless_browser() -> str | None:
    """Locate Chrome, Chromium, or Edge across Linux, WSL, macOS, and Windows."""
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return found

    candidates = [
        "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe",
        "/mnt/c/Program Files (x86)/Google/Chrome/Application/chrome.exe",
        "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        "/mnt/c/Program Files/Microsoft/Edge/Application/msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
    ]
    for cand in candidates:
        if cand and Path(cand).exists():
            return cand
    return None


def find_ghostscript() -> str | None:
    """Locate Ghostscript binary for optional <5 MB preview PDF compression."""
    for cand in (
        shutil.which("gs"),
        "/usr/local/bin/gs",
        "/opt/homebrew/bin/gs",
        shutil.which("gswin64c"),
    ):
        if cand and Path(cand).exists():
            return cand
    return None


def badge_box(tag: str, title: str, theme: str, inner_html: str) -> str:
    """Render an unbreakable external-titled semantic callout box."""
    if theme not in BADGE_THEMES:
        raise ValueError(f"Unknown badge_box theme {theme!r}; choose from {list(BADGE_THEMES)}")
    fg, pbg, bbg, bbdr, accent = BADGE_THEMES[theme]
    return (
        '<div class="badge-box-wrap">\n'
        '  <div class="badge-hdr">\n'
        f'    <span class="badge-pill" style="background:{pbg}; color:{fg};">{html.escape(tag)}</span>\n'
        f'    <span class="badge-title" style="color:{fg};">{title}</span>\n'
        '  </div>\n'
        f'  <div class="badge-body" style="background:{bbg}; border-color:{bbdr}; border-left-color:{accent};">\n'
        f'    {inner_html}\n'
        '  </div>\n'
        '</div>'
    )


def build_simple_toc(
    kicker: str,
    title: str,
    subtitle: str,
    chapter_rows: list[tuple[str, str, str]],
    tips_html: str = "",
) -> str:
    """Build Page 1 Main-Chapters-Only Table of Contents using {{TOC:key}} placeholders."""
    trs = []
    for chap_label, chap_title, key in chapter_rows:
        trs.append(
            f"      <tr><td>{chap_label}</td><td>{chap_title}</td><td>{{{{TOC:{key}}}}}</td></tr>"
        )
    tips_block = (
        badge_box("OPEN-BOOK EXAM GUIDE", "Quick Navigation Tips", "teal", tips_html)
        if tips_html
        else ""
    )
    return (
        '<section class="first-section">\n'
        '  <div class="part-banner">\n'
        f'    <p class="part-kicker">{html.escape(kicker)}</p>\n'
        f'    <h1 style="color:#ffffff; margin:0 0 4pt 0; border:none;">{title}</h1>\n'
        f'    <p style="color:#e2e8f0; margin:0; font-size:9.6pt; text-align:left;">{subtitle}</p>\n'
        '  </div>\n'
        '  <h2>Table of Contents (Main Chapters)</h2>\n'
        '  <table class="toc-table">\n'
        '    <thead><tr><th>Chapter</th><th>Main Section Title</th><th style="text-align:center;">Page</th></tr></thead>\n'
        '    <tbody>\n'
        + "\n".join(trs)
        + "\n    </tbody>\n  </table>\n"
        + tips_block
        + "\n</section>"
    )


def audit_pdf(
    pdf_path: Path,
    toc_markers: list[tuple[str, str]] | None = None,
) -> dict:
    """Verify zero unrendered KaTeX ($), zero raw (**), page dimensions, and TOC markers."""
    import pymupdf

    doc = pymupdf.open(pdf_path)
    raw_dollar: list[int] = []
    raw_star: list[int] = []
    sparse_pages: list[tuple[int, int]] = []
    page_sizes: list[tuple[int, float, float]] = []
    discovered_toc: dict[str, str] = {}

    for idx, page in enumerate(doc):
        pnum = idx + 1
        txt = page.get_text()
        if "$" in txt:
            raw_dollar.append(pnum)
        if "**" in txt:
            raw_star.append(pnum)
        if len(txt.strip()) < 100:
            sparse_pages.append((pnum, len(txt.strip())))
        page_sizes.append((pnum, round(page.rect.width, 1), round(page.rect.height, 1)))
        if toc_markers and idx >= 1:
            for key, marker in toc_markers:
                if key not in discovered_toc and marker in txt:
                    discovered_toc[key] = str(pnum)

    total_pages = len(doc)
    doc.close()
    return {
        "pdf_path": str(pdf_path),
        "bytes": pdf_path.stat().st_size,
        "total_pages": total_pages,
        "raw_dollar_pages": raw_dollar,
        "raw_star_pages": raw_star,
        "sparse_pages": sparse_pages,
        "page_sizes": page_sizes,
        "discovered_toc": discovered_toc,
    }


def compress_pdf_under_limit(
    src_pdf: Path,
    dst_pdf: Path,
    max_bytes: int = 4_950_000,
) -> dict:
    """Downsample embedded raster images with Ghostscript until PDF fits under max_bytes."""
    gs = find_ghostscript()
    if not gs:
        raise RuntimeError("Ghostscript binary 'gs' not found on PATH or standard install dirs.")

    tiers = [(120, 0.68), (112, 0.70), (106, 0.72), (96, 0.75), (86, 0.78)]
    tmp_out = dst_pdf.with_name(f".{dst_pdf.stem}_gs_tmp.pdf")
    chosen = None

    for dpi, qf in tiers:
        ps = f"<< /ColorImageDict << /QFactor {qf:.2f} /Blend 1 /HSamples [1 1 1 1] /VSamples [1 1 1 1] >> >> setdistillerparams"
        subprocess.run(
            [
                gs,
                "-sDEVICE=pdfwrite",
                "-dCompatibilityLevel=1.5",
                "-dNOPAUSE",
                "-dQUIET",
                "-dBATCH",
                "-dDetectDuplicateImages=true",
                "-dCompressFonts=true",
                "-dSubsetFonts=true",
                "-dDownsampleColorImages=true",
                "-dColorImageDownsampleType=/Bicubic",
                "-dColorImageDownsampleThreshold=1.1",
                f"-dColorImageResolution={dpi}",
                "-dDownsampleGrayImages=true",
                "-dGrayImageDownsampleType=/Bicubic",
                "-dGrayImageDownsampleThreshold=1.1",
                f"-dGrayImageResolution={dpi}",
                "-dAutoFilterColorImages=false",
                "-dColorImageFilter=/DCTEncode",
                f"-sOutputFile={tmp_out}",
                "-c",
                ps,
                "-f",
                str(src_pdf),
            ],
            check=True,
        )
        size = tmp_out.stat().st_size
        chosen = {"dpi": dpi, "qfactor": qf, "bytes": size}
        if size <= max_bytes:
            break

    shutil.move(str(tmp_out), str(dst_pdf))
    return chosen or {"bytes": dst_pdf.stat().st_size}


def compile_two_pass_pdf(
    title: str,
    toc_builder: Callable[[dict[str, str]], str] | str,
    body_html: str,
    toc_markers: list[tuple[str, str]],
    out_html: Path,
    out_pdf: Path,
    extra_css: str = "",
    compress_under_bytes: int = 4_950_000,
    keep_fullres: bool = True,
) -> dict:
    """Execute 2-pass Chrome build with exact Page 1 TOC numbers, PyMuPDF audit, and <5 MB compression."""
    browser = find_headless_browser()
    if not browser:
        raise RuntimeError("No headless Chrome/Chromium binary found!")

    font_css = build_league_spartan_css()
    katex_css, katex_js, auto_render_js = build_offline_katex()

    def _wrap_doc(front_html: str) -> str:
        safe_title = html.escape(title)
        return (
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            "<meta charset=\"utf-8\"/>\n"
            f"<title>{safe_title}</title>\n"
            f"<style>\n{font_css}\n{katex_css}\n{BASE_EXAM_CSS}\n{extra_css}\n</style>\n"
            "</head>\n<body>\n"
            f"<div class=\"doc-title-marker\" data-title=\"{safe_title}\"></div>\n"
            f"{front_html}\n{body_html}\n"
            f"<script>\n{katex_js}\n</script>\n"
            f"<script>\n{auto_render_js}\n</script>\n"
            "<script>\n"
            "document.addEventListener(\"DOMContentLoaded\", function() {\n"
            "  renderMathInElement(document.body, {\n"
            "    delimiters: [\n"
            "      {left: \"$$\", right: \"$$\", display: true},\n"
            "      {left: \"$\", right: \"$\", display: false}\n"
            "    ],\n"
            "    throwOnError: true\n"
            "  });\n"
            "});\n"
            "</script>\n</body>\n</html>\n"
        )

    def _render_pdf(html_str: str) -> None:
        out_html.write_text(html_str, encoding="utf-8")
        subprocess.run(
            [
                browser,
                "--headless=new",
                "--disable-gpu",
                "--virtual-time-budget=8000",
                f"--print-to-pdf={out_pdf}",
                out_html.resolve().as_uri(),
            ],
            check=True,
        )

    def _apply_toc(toc_map: dict[str, str]) -> str:
        if callable(toc_builder):
            raw = toc_builder(toc_map)
        else:
            raw = str(toc_builder)
        for key, page_str in toc_map.items():
            raw = raw.replace(f"{{{{TOC:{key}}}}}", page_str)
        return raw

    # Pass 1: placeholder TOC to measure real page breaks
    placeholder_map = {k: "00" for k, _ in toc_markers}
    _render_pdf(_wrap_doc(_apply_toc(placeholder_map)))
    pass1 = audit_pdf(out_pdf, toc_markers=toc_markers)
    missing = [k for k, _ in toc_markers if k not in pass1["discovered_toc"]]
    if missing:
        raise RuntimeError(f"TOC markers not found in compiled PDF: {missing}")

    # Pass 2: exact TOC page numbers
    _render_pdf(_wrap_doc(_apply_toc(pass1["discovered_toc"])))
    stats = audit_pdf(out_pdf, toc_markers=toc_markers)
    if stats["raw_dollar_pages"]:
        raise RuntimeError(f"Unrendered KaTeX '$' found on pages: {stats['raw_dollar_pages']}")
    if stats["raw_star_pages"]:
        raise RuntimeError(f"Raw markdown '**' found on pages: {stats['raw_star_pages']}")

    if compress_under_bytes and stats["bytes"] > compress_under_bytes:
        fullres_pdf = out_pdf.with_name(f"{out_pdf.stem}_fullres.pdf")
        shutil.copy2(out_pdf, fullres_pdf)
        comp = compress_pdf_under_limit(fullres_pdf, out_pdf, max_bytes=compress_under_bytes)
        stats["fullres_pdf"] = str(fullres_pdf)
        stats["fullres_bytes"] = fullres_pdf.stat().st_size
        stats["compressed"] = comp
        stats["bytes"] = out_pdf.stat().st_size
        if not keep_fullres:
            fullres_pdf.unlink(missing_ok=True)

    return stats


def render_qa_pages(
    pdf_path: Path,
    out_dir: Path,
    pages: list[int],
    dpi: int = 150,
) -> list[Path]:
    """Render 1-indexed PDF pages to PNGs for mandatory visual inspection."""
    import pymupdf

    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf_path)
    written: list[Path] = []
    for pnum in pages:
        if 1 <= pnum <= len(doc):
            out = out_dir / f"page_{pnum:03d}.png"
            doc[pnum - 1].get_pixmap(dpi=dpi).save(str(out))
            written.append(out)
    doc.close()
    return written
