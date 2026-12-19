"""
Shared publication style utilities following the figures4papers / scientific-figure-making house style.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PALETTE = {
    "blue_main": "#0F4D92",
    "blue_secondary": "#3775BA",
    "green_1": "#DDF3DE",
    "green_2": "#AADCA9",
    "green_3": "#8BCF8B",
    "red_1": "#F6CFCB",
    "red_2": "#E9A6A1",
    "red_strong": "#B64342",
    "neutral": "#CFCECE",
    "neutral_dark": "#5A5A5A",
    "highlight": "#FFD700",
    "teal": "#42949E",
    "violet": "#9A4D8E",
}

DEFAULT_COLORS = [
    PALETTE["blue_main"],
    PALETTE["green_3"],
    PALETTE["red_strong"],
    PALETTE["teal"],
    PALETTE["violet"],
    PALETTE["neutral"],
]


@dataclass(frozen=True)
class FigureStyle:
    font_size: int = 15
    axes_linewidth: float = 2.0
    use_tex: bool = False
    font_family: tuple[str, ...] = ("Arial", "DejaVu Sans", "sans-serif")


def apply_publication_style(style: FigureStyle | None = None) -> None:
    s = style or FigureStyle()
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": list(s.font_family),
            "font.size": s.font_size,
            "axes.titlesize": s.font_size + 1,
            "axes.titleweight": "bold",
            "axes.labelsize": s.font_size,
            "axes.labelweight": "bold",
            "xtick.labelsize": s.font_size - 2,
            "ytick.labelsize": s.font_size - 2,
            "axes.spines.right": False,
            "axes.spines.top": False,
            "axes.linewidth": s.axes_linewidth,
            "xtick.major.width": s.axes_linewidth * 0.8,
            "ytick.major.width": s.axes_linewidth * 0.8,
            "xtick.major.size": 5,
            "ytick.major.size": 5,
            "legend.frameon": False,
            "legend.fontsize": s.font_size - 2,
            "text.usetex": s.use_tex,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
        }
    )


def finalize_figure(
    fig: plt.Figure,
    out_stem: str | Path,
    formats: tuple[str, ...] = ("pdf", "png"),
    dpi: int = 300,
    pad: float = 0.08,
    close: bool = True,
) -> list[Path]:
    stem = Path(out_stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []
    for fmt in formats:
        out_path = stem.with_suffix(f".{fmt}")
        fig.savefig(
            out_path,
            dpi=dpi,
            bbox_inches="tight",
            pad_inches=pad,
            facecolor="white",
        )
        saved.append(out_path)
    if close:
        plt.close(fig)
    return saved
