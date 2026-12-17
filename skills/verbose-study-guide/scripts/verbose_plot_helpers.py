#!/usr/bin/env python3
"""Full-width theoretical curve plotting helpers for verbose-study-guide PDFs."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def create_fullwidth_curve(
    figsize: tuple[float, float] = (9.2, 3.6),
    dpi: int = 220,
) -> tuple[plt.Figure, plt.Axes]:
    """Create a borderless full-width Matplotlib figure matching A4 portrait column proportions."""
    fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")
    return fig, ax


def style_axes(
    ax: plt.Axes,
    xlabel: str,
    ylabel: str,
    title: str = "",
) -> None:
    """Apply clean editorial spines, subtle gridlines, and explicit variable labels."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#334155")
    ax.spines["bottom"].set_color("#334155")
    ax.spines["left"].set_linewidth(1.1)
    ax.spines["bottom"].set_linewidth(1.1)
    ax.grid(True, linestyle=":", linewidth=0.75, color="#cbd5e1", alpha=0.9)
    if "\n" not in ylabel and len(ylabel) > 24 and ": " in ylabel:
        ylabel = ylabel.replace(": ", ":\n", 1)
    ax.set_xlabel(xlabel, fontsize=8.8, fontweight="bold", color="#0f172a", labelpad=5)
    ax.set_ylabel(ylabel, fontsize=8.5, fontweight="bold", color="#0f172a", labelpad=5)
    if title:
        ax.set_title(title, fontsize=10.2, fontweight="bold", color="#1e3a8a", pad=7)
    ax.tick_params(colors="#334155", labelsize=8.2)


def annotate_point(
    ax: plt.Axes,
    xy: tuple[float, float],
    xytext: tuple[float, float],
    text: str,
    color: str = "#dc2626",
) -> None:
    """Highlight an operating point or threshold with a crisp marker and non-overlapping callout."""
    ax.plot(xy[0], xy[1], marker="o", markersize=6.0, color=color, zorder=5)
    ax.annotate(
        text,
        xy=xy,
        xytext=xytext,
        fontsize=8.3,
        fontweight="bold",
        color=color,
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff1f2", ec=color, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=color, lw=1.1),
        zorder=6,
    )


def save_plot(fig: plt.Figure, out_path: Path, dpi: int = 220) -> Path:
    """Save tight PNG/SVG plot and close Matplotlib figure to prevent memory growth."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(pad=0.6)
    fig.savefig(out_path, dpi=dpi, facecolor="#ffffff", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return out_path
