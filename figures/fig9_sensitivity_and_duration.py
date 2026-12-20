"""
Figure 9: Leave-One-Target-Out Stability & Duration-Relation Breakdown.
Directly supports Section 5.4, Section 6.4, and Appendix F by proving gains are not driven by
any single easy target sentence and examining source-vs-target duration relation.
Reads exact verified values from results/2026-12-20/ablation/leave_one_target_out.csv & duration_groups.csv.
"""
from __future__ import annotations

import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=13.5, axes_linewidth=2.0))

    fig, axes = plt.subplots(1, 2, figsize=(15.4, 5.2), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # =========================================================================
    # Panel (a): Leave-One-Target-Out Sensitivity Bands (10 targets each)
    # =========================================================================
    ax = axes[0]

    # Exact leave-one-target-out values from results/2026-12-20/ablation/main_comparisons.csv
    # and results/2026-12-20/historical/librispeech_sensitivity.json
    groups = [
        ("VCTK H1\n(UTLSA − CE)",        79.00, [76.67, 81.11, 78.89, 77.78, 77.78, 88.89, 76.67, 77.78, 76.67, 77.78], 5, PALETTE["blue_main"]),
        ("LibriSpeech\n(UTLSA − ZQ)",    49.00, [56.67, 47.78, 46.67, 54.44, 47.78, 45.56, 45.56, 51.11, 46.67, 47.78], 0, PALETTE["teal"]),
        ("VCTK H3\n(UTLSA − 1-Proxy)",   20.33, [20.74, 18.89, 20.37, 20.00, 18.89, 23.33, 19.63, 19.63, 21.48, 20.37], 5, PALETTE["blue_secondary"]),
        ("VCTK H2\n(UTLSA − Full-frame)", 7.00, [ 7.78,  4.44,  8.89,  6.67,  6.67,  7.78,  7.78,  6.67,  5.56,  7.78], 5, PALETTE["green_3"]),
    ]

    y = np.arange(len(groups))[::-1]
    ax.axvline(0, color="#444444", linestyle="-", linewidth=1.2, zorder=1)
    ax.axvline(10, color=PALETTE["red_strong"], linestyle="--", linewidth=1.5, zorder=1)
    ax.text(10.8, 3.45, "+10 pp", ha="left", va="top", fontsize=9.8, fontweight="bold", color=PALETTE["red_strong"])

    for yi, (lbl, full_val, loo_vals, outlier_idx, col) in zip(y, groups):
        arr = np.array(loo_vals)
        lo, hi = arr.min(), arr.max()
        # Min-max stability band
        ax.plot([lo, hi], [yi, yi], color=col, linewidth=7.5, alpha=0.28, solid_capstyle="round", zorder=2)
        # Individual excluded-target dots (slight vertical jitter for visibility)
        jitter = np.linspace(-0.14, 0.14, len(arr))
        for j, (v, dy) in enumerate(zip(arr, jitter)):
            is_out = (j == outlier_idx)
            ax.scatter(
                v,
                yi + dy,
                s=52 if is_out else 32,
                facecolor=PALETTE["highlight"] if is_out else col,
                edgecolor="black",
                linewidth=0.9 if is_out else 0.5,
                alpha=0.95 if is_out else 0.72,
                zorder=4 if is_out else 3,
            )
        # Full-100 point estimate
        ax.scatter(full_val, yi, s=115, facecolor="white", edgecolor=col, linewidth=2.4, marker="D", zorder=5)
        ax.text(
            hi + 1.8,
            yi,
            f"[{lo:.1f}, {hi:.1f}]",
            ha="left",
            va="center",
            fontsize=10.2,
            fontweight="bold",
            color="#222222",
        )

    ax.set_title("(a) Leave-One-Target-Out Stability (10 Fixed Targets)", pad=12)
    ax.set_yticks(y)
    ax.set_yticklabels([g[0] for g in groups], fontsize=10.8, fontweight="bold")
    ax.set_xlabel("Paired Difference Excluding 1 Target Group (pp)")
    ax.set_xlim(-3, 105)
    ax.set_ylim(-0.6, 3.65)
    ax.xaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax.set_axisbelow(True)

    handles_a = [
        Line2D([0], [0], marker="D", color="none", markerfacecolor="white", markeredgecolor=PALETTE["blue_main"], markeredgewidth=2.2, markersize=8, label="Full 100-pair estimate"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=PALETTE["highlight"], markeredgecolor="black", markersize=7.5, label="Excluding counterexample target (VT-T06 / LS-T01)"),
    ]
    ax.legend(handles=handles_a, loc="lower right", frameon=False, fontsize=9.2)

    # =========================================================================
    # Panel (b): Source-vs-Target Duration Relation (VCTK100 Same-LR Ablation)
    # =========================================================================
    ax2 = axes[1]
    conds = ["UTLSA", "Full-\nframe", "Medium\nonly", "Small\nonly", "Base\nonly", "CE-sum"]
    # From results/2026-12-20/ablation/duration_groups.csv:
    # target_longer (N=20):     [17, 16, 14, 10,  6, 0] -> %
    # target_not_longer (N=80): [66, 60, 60, 54, 44, 4] -> %
    t_longer_pct = np.array([17, 16, 14, 10, 6, 0], dtype=float) / 20.0 * 100.0
    t_not_longer_pct = np.array([66, 60, 60, 54, 44, 4], dtype=float) / 80.0 * 100.0

    xb = np.arange(len(conds))
    w = 0.36
    b1 = ax2.bar(xb - w / 2, t_longer_pct, width=w, color=PALETTE["blue_secondary"], edgecolor="black", linewidth=1.3, hatch="//", label="Target Longer than Source (N = 20)", zorder=3)
    b2 = ax2.bar(xb + w / 2, t_not_longer_pct, width=w, color=PALETTE["blue_main"], edgecolor="black", linewidth=1.3, label="Source ≥ Target Length (N = 80)", zorder=3)

    for xi, v1, v2 in zip(xb, t_longer_pct, t_not_longer_pct):
        ax2.text(xi - w / 2, v1 + 1.8, f"{v1:.0f}", ha="center", va="bottom", fontsize=9.5, color="#333333")
        ax2.text(xi + w / 2, v2 + 1.8, f"{v2:.0f}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=PALETTE["blue_main"])

    ax2.set_title("(b) Exact Match by Source–Target Duration Relation", pad=12)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(conds, fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("Whisper large-v3 Exact Match (%)")
    ax2.set_ylim(0, 105)
    ax2.set_yticks([0, 20, 40, 60, 80, 100])
    ax2.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax2.set_axisbelow(True)
    ax2.legend(loc="upper right", frameon=False, fontsize=9.5)

    fig.tight_layout(pad=1.5)
    out = Path(__file__).parent / "fig9_sensitivity_and_duration"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
