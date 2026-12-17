#!/usr/bin/env python3
"""Planar, zero-crossing vector SVG circuit primitives for exam guides and reference sheets."""

from __future__ import annotations

import html
import math


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def lbl(
    x: float,
    y: float,
    text: str,
    anchor: str = "middle",
    size: float = 7.4,
    color: str = "#0f172a",
    bold: bool = False,
    italic: bool = False,
    baseline: str = "auto",
) -> str:
    fw = "700" if bold else "500"
    fs = "italic" if italic else "normal"
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
        f'dominant-baseline="{baseline}" '
        f'font-family="Helvetica, Arial, sans-serif" font-size="{size:.1f}" '
        f'font-weight="{fw}" font-style="{fs}" fill="{color}">{_esc(text)}</text>'
    )


def wire(
    pts: list[tuple[float, float]],
    color: str = "#1e293b",
    sw: float = 1.35,
    dashed: bool = False,
) -> str:
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="3,2.5"' if dashed else ""
    return (
        f'<polyline points="{pstr}" fill="none" stroke="{color}" '
        f'stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
    )


def dot(x: float, y: float, r: float = 2.1, color: str = "#0f172a") -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}"/>'


def pin(
    x: float,
    y: float,
    text: str = "",
    pos: str = "above",
    color: str = "#1d4ed8",
    tcolor: str = "#0f172a",
) -> str:
    out = [
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#ffffff" '
        f'stroke="{color}" stroke-width="1.35"/>'
    ]
    if text:
        if pos == "above":
            out.append(lbl(x, y - 5.5, text, anchor="middle", size=7.2, color=tcolor, bold=True))
        elif pos == "below":
            out.append(lbl(x, y + 11.0, text, anchor="middle", size=7.2, color=tcolor, bold=True))
        elif pos == "left":
            out.append(lbl(x - 5.0, y, text, anchor="end", size=7.2, color=tcolor, bold=True, baseline="central"))
        elif pos == "right":
            out.append(lbl(x + 5.0, y, text, anchor="start", size=7.2, color=tcolor, bold=True, baseline="central"))
    return "".join(out)


def gnd(x: float, y: float, color: str = "#1e293b", text: str = "") -> str:
    parts = [
        wire([(x, y), (x, y + 4)], color=color, sw=1.3),
        f'<line x1="{x-6:.1f}" y1="{y+4:.1f}" x2="{x+6:.1f}" y2="{y+4:.1f}" stroke="{color}" stroke-width="1.4" stroke-linecap="round"/>',
        f'<line x1="{x-4:.1f}" y1="{y+6.8:.1f}" x2="{x+4:.1f}" y2="{y+6.8:.1f}" stroke="{color}" stroke-width="1.3" stroke-linecap="round"/>',
        f'<line x1="{x-1.8:.1f}" y1="{y+9.5:.1f}" x2="{x+1.8:.1f}" y2="{y+9.5:.1f}" stroke="{color}" stroke-width="1.2" stroke-linecap="round"/>',
    ]
    if text:
        parts.append(lbl(x + 8, y + 6.5, text, anchor="start", size=6.6, color="#475569", bold=True, baseline="central"))
    return "".join(parts)


def vcc(x: float, y: float, text: str = "Vcc", color: str = "#b91c1c") -> str:
    return (
        wire([(x, y), (x, y - 6)], color=color, sw=1.3)
        + f'<line x1="{x-5:.1f}" y1="{y-6:.1f}" x2="{x+5:.1f}" y2="{y-6:.1f}" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>'
        + lbl(x, y - 9.0, text, anchor="middle", size=7.1, color=color, bold=True)
    )


def resistor_h(
    x1: float,
    x2: float,
    y: float,
    text: str = "",
    lpos: str = "top",
    sensor: bool = False,
) -> str:
    if x2 < x1:
        x1, x2 = x2, x1
    mid = (x1 + x2) / 2.0
    zw = min(22.0, (x2 - x1) * 0.72)
    sx1, sx2 = mid - zw / 2.0, mid + zw / 2.0
    step = zw / 6.0
    amp = 3.8
    pts = [(x1, y), (sx1, y)]
    for i in range(6):
        px = sx1 + (i + 0.5) * step
        py = y - amp if i % 2 == 0 else y + amp
        pts.append((px, py))
    pts.extend([(sx2, y), (x2, y)])
    col = "#0f766e" if sensor else "#1e293b"
    out = [wire(pts, color=col, sw=1.35)]
    if sensor:
        out.append(
            f'<line x1="{mid-9:.1f}" y1="{y+6:.1f}" x2="{mid+9:.1f}" y2="{y-6:.1f}" '
            f'stroke="#0d9488" stroke-width="1.15" stroke-linecap="round"/>'
            f'<polygon points="{mid+9.5:.1f},{y-6.3:.1f} {mid+5.2:.1f},{y-6.0:.1f} {mid+7.5:.1f},{y-2.5:.1f}" fill="#0d9488"/>'
        )
    if text:
        tcol = "#0f766e" if sensor else "#0f172a"
        if lpos == "top":
            out.append(lbl(mid, y - 6.8, text, anchor="middle", size=7.1, color=tcol, bold=sensor))
        else:
            out.append(lbl(mid, y + 12.2, text, anchor="middle", size=7.1, color=tcol, bold=sensor))
    return "".join(out)


def resistor_v(
    x: float,
    y1: float,
    y2: float,
    text: str = "",
    lpos: str = "left",
    sensor: bool = False,
) -> str:
    if y2 < y1:
        y1, y2 = y2, y1
    mid = (y1 + y2) / 2.0
    zh = min(22.0, (y2 - y1) * 0.72)
    sy1, sy2 = mid - zh / 2.0, mid + zh / 2.0
    step = zh / 6.0
    amp = 3.8
    pts = [(x, y1), (x, sy1)]
    for i in range(6):
        py = sy1 + (i + 0.5) * step
        px = x - amp if i % 2 == 0 else x + amp
        pts.append((px, py))
    pts.extend([(x, sy2), (x, y2)])
    col = "#0f766e" if sensor else "#1e293b"
    out = [wire(pts, color=col, sw=1.35)]
    if sensor:
        out.append(
            f'<line x1="{x-7:.1f}" y1="{mid+7:.1f}" x2="{x+7:.1f}" y2="{mid-7:.1f}" '
            f'stroke="#0d9488" stroke-width="1.15" stroke-linecap="round"/>'
            f'<polygon points="{x+7.5:.1f},{mid-7.5:.1f} {x+3.5:.1f},{mid-6.5:.1f} {x+6.5:.1f},{mid-3.5:.1f}" fill="#0d9488"/>'
        )
    if text:
        tcol = "#0f766e" if sensor else "#0f172a"
        if lpos == "left":
            out.append(lbl(x - 7.5, mid, text, anchor="end", size=7.1, color=tcol, bold=sensor, baseline="central"))
        else:
            out.append(lbl(x + 7.5, mid, text, anchor="start", size=7.1, color=tcol, bold=sensor, baseline="central"))
    return "".join(out)


def resistor_diag(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    text: str = "",
    label_dx: float = 0.0,
    label_dy: float = 0.0,
    anchor: str = "middle",
    sensor: bool = False,
) -> str:
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    zw = min(22.0, L * 0.55)
    start = (L - zw) / 2.0
    step = zw / 6.0
    amp = 3.6
    pts = [(x1, y1), (x1 + ux * start, y1 + uy * start)]
    for i in range(6):
        s = start + (i + 0.5) * step
        off = amp if i % 2 == 0 else -amp
        pts.append((x1 + ux * s + nx * off, y1 + uy * s + ny * off))
    pts.extend([(x1 + ux * (start + zw), y1 + uy * (start + zw)), (x2, y2)])
    col = "#0f766e" if sensor else "#1e293b"
    out = [wire(pts, color=col, sw=1.35)]
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    if text:
        out.append(lbl(mx + label_dx, my + label_dy, text, anchor=anchor, size=7.1, color=col, bold=sensor, baseline="central"))
    return "".join(out)


def cap_h(
    x1: float,
    x2: float,
    y: float,
    text: str = "",
    lpos: str = "top",
    color: str = "#1e293b",
    dashed: bool = False,
) -> str:
    if x2 < x1:
        x1, x2 = x2, x1
    mid = (x1 + x2) / 2.0
    g = 2.3
    out = [
        wire([(x1, y), (mid - g, y)], color=color, sw=1.3, dashed=dashed),
        wire([(mid + g, y), (x2, y)], color=color, sw=1.3, dashed=dashed),
        f'<line x1="{mid-g:.1f}" y1="{y-6:.1f}" x2="{mid-g:.1f}" y2="{y+6:.1f}" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>',
        f'<line x1="{mid+g:.1f}" y1="{y-6:.1f}" x2="{mid+g:.1f}" y2="{y+6:.1f}" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>',
    ]
    if text:
        if lpos == "top":
            out.append(lbl(mid, y - 8.2, text, anchor="middle", size=7.0, color=color))
        else:
            out.append(lbl(mid, y + 13.5, text, anchor="middle", size=7.0, color=color))
    return "".join(out)


def cap_v(
    x: float,
    y1: float,
    y2: float,
    text: str = "",
    lpos: str = "right",
    color: str = "#1e293b",
    dashed: bool = False,
) -> str:
    if y2 < y1:
        y1, y2 = y2, y1
    mid = (y1 + y2) / 2.0
    g = 2.3
    out = [
        wire([(x, y1), (x, mid - g)], color=color, sw=1.3, dashed=dashed),
        wire([(x, mid + g), (x, y2)], color=color, sw=1.3, dashed=dashed),
        f'<line x1="{x-6:.1f}" y1="{mid-g:.1f}" x2="{x+6:.1f}" y2="{mid-g:.1f}" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>',
        f'<line x1="{x-6:.1f}" y1="{mid+g:.1f}" x2="{x+6:.1f}" y2="{mid+g:.1f}" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>',
    ]
    if text:
        if lpos == "left":
            out.append(lbl(x - 8.0, mid, text, anchor="end", size=7.0, color=color, baseline="central"))
        else:
            out.append(lbl(x + 8.0, mid, text, anchor="start", size=7.0, color=color, baseline="central"))
    return "".join(out)


def diode_h(
    x1: float,
    x2: float,
    y: float,
    text: str = "",
    lpos: str = "top",
    color: str = "#0f766e",
    fill: str = "#ccfbf1",
) -> str:
    mid = (x1 + x2) / 2.0
    d = 1 if x2 >= x1 else -1
    out = [
        wire([(x1, y), (mid - 4.5 * d, y)], color=color, sw=1.3),
        wire([(mid + 4.5 * d, y), (x2, y)], color=color, sw=1.3),
        f'<polygon points="{mid-4.5*d:.1f},{y-5:.1f} {mid-4.5*d:.1f},{y+5:.1f} {mid+4.5*d:.1f},{y:.1f}" fill="{fill}" stroke="{color}" stroke-width="1.25"/>',
        f'<line x1="{mid+4.5*d:.1f}" y1="{y-5:.1f}" x2="{mid+4.5*d:.1f}" y2="{y+5:.1f}" stroke="{color}" stroke-width="1.45" stroke-linecap="round"/>',
    ]
    if text:
        if lpos == "top":
            out.append(lbl(mid, y - 7.5, text, anchor="middle", size=7.0, color=color, bold=True))
        else:
            out.append(lbl(mid, y + 12.5, text, anchor="middle", size=7.0, color=color, bold=True))
    return "".join(out)


def diode_v(
    x: float,
    y1: float,
    y2: float,
    text: str = "",
    lpos: str = "right",
    color: str = "#0f766e",
    fill: str = "#ccfbf1",
    schottky: bool = False,
) -> str:
    mid = (y1 + y2) / 2.0
    d = 1 if y2 >= y1 else -1
    parts = [
        wire([(x, y1), (x, mid - 4.5 * d)], color=color, sw=1.3),
        wire([(x, mid + 4.5 * d), (x, y2)], color=color, sw=1.3),
        f'<polygon points="{x-5:.1f},{mid-4.5*d:.1f} {x+5:.1f},{mid-4.5*d:.1f} {x:.1f},{mid+4.5*d:.1f}" fill="{fill}" stroke="{color}" stroke-width="1.25"/>',
        f'<line x1="{x-5:.1f}" y1="{mid+4.5*d:.1f}" x2="{x+5:.1f}" y2="{mid+4.5*d:.1f}" stroke="{color}" stroke-width="1.45" stroke-linecap="round"/>',
    ]
    if schottky:
        cy = mid + 4.5 * d
        parts.append(
            f'<polyline points="{x-5:.1f},{cy+2.0*d:.1f} {x-5:.1f},{cy:.1f} {x+5:.1f},{cy:.1f} {x+5:.1f},{cy-2.0*d:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="1.2"/>'
        )
    if text:
        if lpos == "left":
            parts.append(lbl(x - 7.5, mid, text, anchor="end", size=6.9, color=color, bold=True, baseline="central"))
        else:
            parts.append(lbl(x + 7.5, mid, text, anchor="start", size=6.9, color=color, bold=True, baseline="central"))
    return "".join(parts)


def opamp(
    cx: float,
    cy: float,
    w: float = 32.0,
    h: float = 28.0,
    plus_top: bool = True,
    name: str = "",
) -> tuple[str, tuple[float, float], tuple[float, float], tuple[float, float]]:
    xl = cx - w / 2.0
    xr = cx + w / 2.0
    yt = cy - h / 2.0
    yb = cy + h / 2.0
    pin_dy = h * 0.24
    in_top = (xl, cy - pin_dy)
    in_bot = (xl, cy + pin_dy)
    out = (xr, cy)

    top_sym = "+" if plus_top else "−"
    bot_sym = "−" if plus_top else "+"
    top_col = "#047857" if plus_top else "#b91c1c"
    bot_col = "#b91c1c" if plus_top else "#047857"

    svg = [
        f'<polygon points="{xl:.1f},{yt:.1f} {xl:.1f},{yb:.1f} {xr:.1f},{cy:.1f}" '
        f'fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.45" stroke-linejoin="round"/>',
        lbl(xl + 5.2, in_top[1], top_sym, anchor="middle", size=8.0, color=top_col, bold=True, baseline="central"),
        lbl(xl + 5.2, in_bot[1], bot_sym, anchor="middle", size=8.5, color=bot_col, bold=True, baseline="central"),
    ]
    if name:
        svg.append(lbl(cx + 1.5, cy, name, anchor="middle", size=6.6, color="#1e3a8a", bold=True, baseline="central"))
    return "".join(svg), in_top, in_bot, out


def box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    sub: str = "",
    fill: str = "#f8fafc",
    stroke: str = "#334155",
    tcol: str = "#0f172a",
    scol: str = "#475569",
    tsize: float = 7.1,
    ssize: float = 6.2,
) -> str:
    cx = x + w / 2.0
    parts = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3.2" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.25"/>'
    ]
    if sub:
        parts.append(lbl(cx, y + h * 0.36, title, anchor="middle", size=tsize, color=tcol, bold=True, baseline="central"))
        parts.append(lbl(cx, y + h * 0.72, sub, anchor="middle", size=ssize, color=scol, baseline="central"))
    else:
        parts.append(lbl(cx, y + h / 2.0, title, anchor="middle", size=tsize, color=tcol, bold=True, baseline="central"))
    return "".join(parts)


def wrap_svg(inner: str, vw: float = 280.0, vh: float = 104.0) -> str:
    return (
        f'<svg viewBox="0 0 {vw:.0f} {vh:.0f}" width="100%" height="100%" '
        'xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">'
        + inner
        + "</svg>"
    )
