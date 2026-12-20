"""
Figure 6: VCTK100 Six-Condition Same-LR Controlled Ablation (H1, H2, H3).
Exact verified values from results/2026-12-20/ablation/main_results.csv & main_comparisons.csv.
(a) Held-out Whisper large-v3 exact match (%) and mean target WER across all 6 conditions (lr=0.003, N=100).
(b) Paired transfer gain (UTLSA - Control) forest plot with 95% CI, Bonferroni 98.33% CI, and +10 pp margin.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=13.5, axes_linewidth=2.0))

    fig, axes = plt.subplots(
        1,
        2,
        figsize=(15.6, 5.5),
        gridspec_kw={"width_ratios": [1.08, 1.05], "wspace": 0.34},
    )

    # =========================================================================
    # Panel (a): 6-Condition Controlled Ablation Bars (VCTK100, lr=0.003)
    # =========================================================================
    ax = axes[0]
    conds = [
        "UTLSA\n(Full)",
        "Full-frame\n(H2)",
        "Medium\nonly",
        "Small\nonly",
        "Base\nonly",
        "CE-sum\n(H1)",
    ]
    hits = np.array([83, 76, 74, 64, 50, 4], dtype=float)
    wers = [0.069, 0.095, 0.192, 0.208, 0.409, 1.036]

    colors = [
        PALETTE["blue_main"],       # UTLSA Full
        PALETTE["blue_secondary"],  # Full-frame
        PALETTE["green_3"],         # Medium-only
        PALETTE["green_2"],         # Small-only
        PALETTE["green_1"],         # Base-only
        PALETTE["red_strong"],      # CE-sum
    ]
    hatches = ["", "//", "", "\\\\", "..", "xx"]

    x = np.arange(len(conds))
    bars = ax.bar(
        x,
        hits,
        width=0.62,
        color=colors,
        edgecolor="black",
        linewidth=1.5,
        zorder=3,
    )
    for b, h in zip(bars, hatches):
        if h:
            b.set_hatch(h)

    # Single-proxy mean reference line (62.67%)
    ax.axhline(62.67, color="#2E6B30", linestyle="--", linewidth=1.6, alpha=0.85, zorder=2)
    ax.text(
        5.38,
        64.5,
        "Single-proxy\nmean (62.7%)",
        ha="right",
        va="bottom",
        fontsize=9.5,
        fontweight="bold",
        color="#2E6B30",
    )

    for xi, v, w in zip(x, hits, wers):
        ax.text(
            xi,
            v + 1.8,
            f"{int(v)}%\n({w:.2f})",
            ha="center",
            va="bottom",
            fontsize=10.5,
            fontweight="bold" if xi == 0 else "normal",
            color=PALETTE["blue_main"] if xi == 0 else "#222222",
            linespacing=1.15,
        )

    ax.set_title("(a) VCTK100 Same-LR Ablation (lr = 0.003, N = 100)", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(conds, fontsize=11, fontweight="bold")
    ax.set_ylabel("Whisper large-v3 Exact Match (%)")
    ax.set_ylim(0, 102)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax.set_axisbelow(True)

    # Compact note for parenthetical WER
    ax.text(
        0.02,
        0.95,
        "Labels: Exact Match % (Mean Target WER)",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=9.5,
        color="#555555",
    )

    # =========================================================================
    # Panel (b): Paired Difference Forest Plot (UTLSA - Control)
    # =========================================================================
    ax2 = axes[1]
    # (label, delta, ci95_lo, ci95_hi, fam_lo, fam_hi, is_primary, color)
    rows = [
        ("H1: vs. CE-sum",            79.00, 70.0, 87.0, 68.00, 89.00, True,  PALETTE["blue_main"]),
        ("H3: vs. Single-Proxy Mean", 20.33, 14.0, 27.0, 12.67, 28.33, True,  PALETTE["blue_main"]),
        ("H2: vs. Full-frame",         7.00,  1.0, 14.0,  0.00, 15.00, True,  PALETTE["blue_secondary"]),
        ("Aux: vs. Base-only",        33.00, 23.0, 43.0,  None,  None, False, PALETTE["teal"]),
        ("Aux: vs. Small-only",       19.00, 11.0, 28.0,  None,  None, False, PALETTE["teal"]),
        ("Aux: vs. Medium-only",       9.00,  3.0, 16.0,  None,  None, False, PALETTE["teal"]),
    ]

    # Put a small extra vertical gap between primary (top 3) and auxiliary (bottom 3)
    y_pos = np.array([5.4, 4.4, 3.4, 2.0, 1.0, 0.0])

    # Zero & +10 pp threshold reference lines
    ax2.axvline(0, color="#444444", linestyle="-", linewidth=1.3, zorder=1)
    ax2.axvline(10, color=PALETTE["red_strong"], linestyle="--", linewidth=1.7, zorder=2)
    ax2.text(
        10.8,
        5.92,
        "+10 pp margin",
        ha="left",
        va="top",
        fontsize=10,
        fontweight="bold",
        color=PALETTE["red_strong"],
    )

    # Divider line between Primary H1-H3 and Auxiliary single-proxy comparisons
    ax2.axhline(2.7, color="#999999", linestyle=":", linewidth=1.2, zorder=1)

    for yi, (lbl, d, lo95, hi95, flo, fhi, is_prim, col) in zip(y_pos, rows):
        # Family-wise Bonferroni 98.33% CI (thin whisker with caps)
        if flo is not None and fhi is not None:
            ax2.plot([flo, fhi], [yi, yi], color=col, linewidth=1.8, alpha=0.65, zorder=3)
            ax2.plot([flo, flo], [yi - 0.13, yi + 0.13], color=col, linewidth=1.6, alpha=0.75, zorder=3)
            ax2.plot([fhi, fhi], [yi - 0.13, yi + 0.13], color=col, linewidth=1.6, alpha=0.75, zorder=3)

        # Descriptive 95% CI (thick bar)
        ax2.plot([lo95, hi95], [yi, yi], color=col, linewidth=4.6, solid_capstyle="round", zorder=4)

        # Point estimate marker
        ax2.scatter(
            d,
            yi,
            s=110 if is_prim else 85,
            facecolor="white" if not is_prim else col,
            edgecolor="black",
            linewidth=1.6,
            marker="D" if is_prim else "o",
            zorder=5,
        )

        # Numeric label neatly placed to the right of the widest bound
        right_edge = fhi if fhi is not None else hi95
        ax2.text(
            right_edge + 2.0,
            yi,
            f"+{d:.1f}" if d % 1 else f"+{int(d)}",
            ha="left",
            va="center",
            fontsize=10.8,
            fontweight="bold" if is_prim else "normal",
            color=col if is_prim else "#333333",
        )

    ax2.set_title("(b) Paired Gain (UTLSA − Control) & Intervals", pad=12)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([r[0] for r in rows], fontsize=11, fontweight="bold")
    ax2.set_xlabel("Paired Exact Match Difference (percentage points)")
    ax2.set_xlim(-6, 102)
    ax2.set_xticks([0, 10, 20, 40, 60, 80, 100])
    ax2.set_ylim(-0.65, 6.05)
    ax2.xaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax2.set_axisbelow(True)

    legend_handles = [
        Line2D([0], [0], color=PALETTE["blue_main"], lw=4.5, marker="D", markersize=7.5, markeredgecolor="black", label="Primary (H1–H3): 95% CI"),
        Line2D([0], [0], color=PALETTE["blue_main"], lw=1.8, alpha=0.7, label="Bonferroni 98.33% CI (whisker)"),
        Line2D([0], [0], color=PALETTE["teal"], lw=4.5, marker="o", markersize=7.0, markerfacecolor="white", markeredgecolor="black", label="Auxiliary single-proxy: 95% CI"),
    ]
    ax2.legend(
        handles=legend_handles,
        loc="lower right",
        frameon=False,
        fontsize=9.5,
    )

    fig.subplots_adjust(wspace=0.40)
    out = Path(__file__).parent / "fig6_vctk_ablation"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
