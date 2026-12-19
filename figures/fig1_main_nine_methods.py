"""
Figure 1: Cross-Dataset Nine-Method Main Transfer Comparison (LibriSpeech100 & VCTK100).
Follows figures4papers house style (PALETTE, minimalist spines, print-safe edges/hatching).
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=14, axes_linewidth=2.0))

    # Ordered by average held-out Whisper large-v3 exact sentence hit rate (%)
    methods = [
        "UTLSA\n(Ours)",
        "Full-frame",
        "ARO\n(adapt)",
        "ZQ\n(adapt)",
        "WWYPF\n(adapt)",
        "TimeShuffle\n(adapt)",
        "DGWE\n(adapt)",
        "CE-sum",
        "RGE\n(adapt)",
    ]

    # Exact values from ModelScope / GitHub verified records (N=100 per method per corpus)
    # LibriSpeech100: round2 UTLSA (67) & ZQ (18); round1 Full-frame (38), CE (2), DGWE (1), RGE (1+1u);
    #                 round3 WWYPF (9+2u), ARO (7), TS (3)
    ls_hits = np.array([67, 38, 7, 18, 9, 3, 1, 2, 1], dtype=float)
    ls_unknown = np.array([0, 0, 0, 0, 2, 0, 0, 0, 1], dtype=float)

    # VCTK100 (2026-12-19 nine-method checkpoint scope, 0 unknown on large-v3)
    vctk_hits = np.array([83, 80, 31, 29, 16, 14, 4, 3, 3], dtype=float)

    # Semantic color mapping:
    # Blues = Encoder representation alignment (proposed / full-frame ablation)
    # Reds = Decoder-supervised / external transfer baselines
    # Neutral = Gradient-free / zeroth-order baselines
    bar_colors = [
        PALETTE["blue_main"],       # UTLSA
        PALETTE["blue_secondary"],  # Full-frame
        PALETTE["red_strong"],      # ARO
        PALETTE["red_strong"],      # ZQ
        PALETTE["red_2"],           # WWYPF
        PALETTE["red_2"],           # TimeShuffle
        PALETTE["neutral"],         # DGWE
        PALETTE["red_1"],           # CE-sum
        PALETTE["neutral"],         # RGE
    ]
    bar_hatches = ["", "//", "", "", "", "", "..", "xx", ".."]

    fig, axes = plt.subplots(1, 2, figsize=(15.5, 5.2), sharey=True)
    x = np.arange(len(methods))
    width = 0.66

    panels = [
        (axes[0], "(a) LibriSpeech100 (Dev Panel, N = 100)", ls_hits, ls_unknown),
        (axes[1], "(b) VCTK100 (Cross-Corpus Panel, N = 100)", vctk_hits, np.zeros_like(vctk_hits)),
    ]

    for ax, title, vals, unk in panels:
        bars = ax.bar(
            x,
            vals,
            width=width,
            color=bar_colors,
            edgecolor="black",
            linewidth=1.5,
            zorder=3,
        )
        for bar, h in zip(bars, bar_hatches):
            if h:
                bar.set_hatch(h)

        # Show logical unknown upper bound if any
        for xi, v, u in zip(x, vals, unk):
            if u > 0:
                ax.bar(
                    xi,
                    u,
                    bottom=v,
                    width=width,
                    color="white",
                    edgecolor="black",
                    linewidth=1.2,
                    linestyle="--",
                    zorder=3,
                )
            label = f"{int(v)}" if u == 0 else f"{int(v)}*"
            ax.text(
                xi,
                v + u + 1.8,
                label,
                ha="center",
                va="bottom",
                fontsize=12.5,
                fontweight="bold" if xi == 0 else "normal",
                color=PALETTE["blue_main"] if xi == 0 else "black",
            )

        ax.set_title(title, pad=12)
        ax.set_xticks(x)
        ax.set_xticklabels(methods, fontsize=10.5)
        ax.set_ylim(0, 96)
        ax.set_yticks([0, 20, 40, 60, 80])
        ax.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
        ax.set_axisbelow(True)

    axes[0].set_ylabel("Whisper large-v3 Exact Match (%)")

    # Shared frameless legend at top
    legend_handles = [
        Patch(facecolor=PALETTE["blue_main"], edgecolor="black", linewidth=1.3, label="UTLSA (Prefix Encoder Alignment)"),
        Patch(facecolor=PALETTE["blue_secondary"], edgecolor="black", linewidth=1.3, hatch="//", label="Full-frame (Encoder Alignment)"),
        Patch(facecolor=PALETTE["red_strong"], edgecolor="black", linewidth=1.3, label="Primary External Baselines (ZQ / ARO)"),
        Patch(facecolor=PALETTE["red_2"], edgecolor="black", linewidth=1.3, label="Other Transfer Baselines (WWYPF / TS)"),
        Patch(facecolor=PALETTE["red_1"], edgecolor="black", linewidth=1.3, hatch="xx", label="Decoder Supervision (CE-sum)"),
        Patch(facecolor=PALETTE["neutral"], edgecolor="black", linewidth=1.3, hatch="..", label="Gradient-Free (RGE / DGWE)"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.13),
        ncol=3,
        frameon=False,
        fontsize=11.5,
        columnspacing=1.4,
    )

    fig.text(
        0.01,
        -0.05,
        "Note: * denotes unknown/truncated readouts preserved in denominator (LibriSpeech: WWYPF +2u, RGE +1u). VCTK100 shows within-budget checkpoint scope.",
        fontsize=9.5,
        color="#555555",
    )

    fig.tight_layout(pad=1.5)
    out = Path(__file__).parent / "fig1_main_nine_methods"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
