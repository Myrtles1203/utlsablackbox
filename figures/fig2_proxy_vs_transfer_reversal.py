"""
Figure 2: Proxy Overfitting vs. Held-Out Transferability Rank Reversal (LibriSpeech100 & VCTK100).
Illustrates the central mechanism finding: tri-proxy joint decoding success does NOT imply large-v3 transfer.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=14, axes_linewidth=2.0))

    methods = [
        "UTLSA (Ours)",
        "Full-frame",
        "ARO (adapt)",
        "ZQ (adapt)",
        "TimeShuffle (adapt)",
        "CE-sum",
    ]

    # Exact values from results/proxy_ensemble_metrics.csv (LS) & experiments/vctk100_20261219/analysis/joint_proxy.csv (VCTK)
    ls_proxy = np.array([8, 8, 81, 99, 98, 99], dtype=float)
    ls_target = np.array([67, 38, 7, 18, 3, 2], dtype=float)

    vctk_proxy = np.array([39, 44, 71, 98, 93, 99], dtype=float)
    vctk_target = np.array([83, 80, 31, 29, 14, 3], dtype=float)

    fig, axes = plt.subplots(1, 2, figsize=(14.2, 5.0), sharey=True)
    y = np.arange(len(methods))[::-1]

    panels = [
        (axes[0], "(a) LibriSpeech100 (N = 100)", ls_proxy, ls_target),
        (axes[1], "(b) VCTK100 (N = 100)", vctk_proxy, vctk_target),
    ]

    for ax, title, p_vals, t_vals in panels:
        for yi, pv, tv in zip(y, p_vals, t_vals):
            is_gain = tv >= pv
            arrow_color = PALETTE["blue_main"] if is_gain else PALETTE["red_strong"]
            # Draw directional arrow from proxy joint hit -> held-out large-v3 hit
            dx = tv - pv
            shrink = 2.6 if abs(dx) > 6 else 0.5
            start_x = pv + np.sign(dx) * shrink
            end_x = tv - np.sign(dx) * shrink
            ax.annotate(
                "",
                xy=(end_x, yi),
                xytext=(start_x, yi),
                arrowprops=dict(
                    arrowstyle="-|>,head_width=0.35,head_length=0.55",
                    color=arrow_color,
                    lw=2.6,
                ),
                zorder=3,
            )
            # Proxy marker (hollow square) & Target marker (filled circle)
            ax.scatter(
                pv,
                yi,
                s=115,
                facecolor="white",
                edgecolor="black",
                linewidth=2.0,
                marker="s",
                zorder=4,
            )
            ax.scatter(
                tv,
                yi,
                s=130,
                facecolor=arrow_color,
                edgecolor="black",
                linewidth=1.6,
                marker="o",
                zorder=5,
            )
            # Delta annotation placed neatly above the arrow midpoint
            mid_x = 0.5 * (pv + tv)
            sign = "+" if dx > 0 else ""
            ax.text(
                mid_x,
                yi + 0.25,
                f"{sign}{int(dx)} pp",
                ha="center",
                va="bottom",
                fontsize=11,
                fontweight="bold",
                color=arrow_color,
            )

        ax.set_title(title, pad=12)
        ax.set_xlim(-6, 108)
        ax.set_xticks([0, 20, 40, 60, 80, 100])
        ax.set_xlabel("Exact Sentence Match Rate (%)")
        ax.set_yticks(y)
        ax.set_yticklabels(methods, fontsize=12.5, fontweight="bold")
        ax.set_ylim(-0.7, len(methods) - 0.2)
        ax.xaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
        ax.set_axisbelow(True)

    # Highlight separation line between representation alignment & decoder-supervised methods
    for ax in axes:
        ax.axhline(3.5, color="#777777", linestyle="--", linewidth=1.2, alpha=0.7)

    legend_handles = [
        Line2D([0], [0], marker="s", color="none", markerfacecolor="white", markeredgecolor="black", markeredgewidth=2.0, markersize=9, label="All-3 Surrogates Joint Hit (base & small & medium)"),
        Line2D([0], [0], marker="o", color=PALETTE["blue_main"], markerfacecolor=PALETTE["blue_main"], markeredgecolor="black", lw=2.5, markersize=9, label="Held-out Whisper large-v3 (Gain over Proxy)"),
        Line2D([0], [0], marker="o", color=PALETTE["red_strong"], markerfacecolor=PALETTE["red_strong"], markeredgecolor="black", lw=2.5, markersize=9, label="Held-out Whisper large-v3 (Collapse from Proxy)"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.11),
        ncol=3,
        frameon=False,
        fontsize=11.0,
    )

    fig.tight_layout(pad=1.5)
    out = Path(__file__).parent / "fig2_proxy_vs_transfer_reversal"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
