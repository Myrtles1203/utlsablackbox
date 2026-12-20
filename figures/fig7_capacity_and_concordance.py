"""
Figure 7: Four-Model Capacity Scaling Curve & Proxy–Held-Out Concordance Decomposition (VCTK100).
Directly supports Section 1 & Section 5.2 (why smaller proxies can unlock stronger held-out large-v3,
and how decoder-supervised baselines collapse into proxy-only overfitting).
Exact verified values from results/2026-12-20/ablation/main_model_metrics.csv, main_proxy_joint.csv,
and results/2026-12-19/main_results.csv.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=13.5, axes_linewidth=2.0))

    fig, axes = plt.subplots(1, 2, figsize=(15.6, 5.4), gridspec_kw={"width_ratios": [1.08, 1.05]})

    # =========================================================================
    # Panel (a): Four-Model Capacity Scaling (base -> small -> medium -> large-v3)
    # =========================================================================
    ax = axes[0]
    models = ["base\n(Surrogate)", "small\n(Surrogate)", "medium\n(Surrogate)", "large-v3\n(Held-out)"]
    xm = np.arange(len(models))

    # Shaded band highlighting held-out evaluation model
    ax.axvspan(2.55, 3.35, color="#EAF2FA", alpha=0.85, zorder=0)
    ax.axvline(2.55, color=PALETTE["blue_secondary"], linestyle="--", linewidth=1.3, alpha=0.7, zorder=1)
    ax.text(2.95, 103.5, "Held-out", ha="center", va="bottom", fontsize=10, fontweight="bold", color=PALETTE["blue_main"])

    series = [
        ("Clean Target (control)", [50, 80, 100, 90], "#777777",              "--", "s", 2.0, 6.5),
        ("UTLSA (Ours)",           [39, 85,  97, 83], PALETTE["blue_main"],   "-",  "o", 3.0, 8.5),
        ("Base-only (H3)",         [39, 43,  45, 50], PALETTE["teal"],        "-.", "D", 2.4, 7.0),
        ("ZQ-adapt",               [98, 98,  98, 29], PALETTE["red_strong"],  "-",  "^", 2.5, 8.0),
        ("CE-sum (H1)",            [98, 98,  98,  4], PALETTE["red_2"],       ":",  "v", 2.4, 7.5),
    ]

    for lbl, vals, col, ls, mk, lw, ms in series:
        ax.plot(
            xm,
            vals,
            color=col,
            linestyle=ls,
            marker=mk,
            linewidth=lw,
            markersize=ms,
            markeredgecolor="black" if col != "#777777" else "#444444",
            markeredgewidth=0.9,
            label=lbl,
            zorder=4 if "UTLSA" in lbl else 3,
        )

    # Annotate key endpoints at large-v3
    endpoints = [
        (3.08, 90, "90%", "#555555"),
        (3.08, 82, "83%", PALETTE["blue_main"]),
        (3.08, 50, "50%", PALETTE["teal"]),
        (3.08, 29, "29%", PALETTE["red_strong"]),
        (3.08,  4,  "4%", "#9E3A3A"),
    ]
    for ex, ey, txt, col in endpoints:
        ax.text(ex, ey, txt, ha="left", va="center", fontsize=10.5, fontweight="bold", color=col)

    ax.set_title("(a) Model-Capacity Scaling on VCTK100 (N = 100)", pad=14)
    ax.set_xticks(xm)
    ax.set_xticklabels(models, fontsize=11, fontweight="bold")
    ax.set_xlim(-0.22, 3.45)
    ax.set_ylim(-4, 110)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_ylabel("Exact Sentence Match Rate (%)")
    ax.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax.set_axisbelow(True)
    ax.legend(loc="lower left", frameon=False, fontsize=9.8)

    # =========================================================================
    # Panel (b): 4-Way Proxy-Joint vs Held-Out Concordance (VCTK100, N=100)
    # =========================================================================
    ax2 = axes[1]
    methods = [
        "UTLSA\n(Ours)",
        "Full-frame\n(lr=.003)",
        "ARO\n(adapt)",
        "ZQ\n(adapt)",
        "TimeShuffle\n(adapt)",
        "CE-sum\n(lr=.003)",
    ]
    # Exact counts from main_proxy_joint.csv (ablation) & joint_proxy.csv (ARO/ZQ/TS)
    both_hit = np.array([39, 40, 24, 29, 14,  4], dtype=float)
    held_only = np.array([44, 36,  7,  0,  0,  0], dtype=float)
    proxy_only = np.array([ 0,  1, 47, 69, 79, 94], dtype=float)
    both_miss = np.array([17, 23, 21,  2,  7,  2], dtype=float)
    unknown = np.array([ 0,  0,  1,  0,  0,  0], dtype=float)

    xb = np.arange(len(methods))
    w = 0.60

    ax2.bar(xb, both_hit, width=w, color=PALETTE["blue_main"], edgecolor="black", linewidth=1.3, label="Both Hit (Proxy & large-v3)", zorder=3)
    ax2.bar(xb, held_only, bottom=both_hit, width=w, color=PALETTE["blue_secondary"], edgecolor="black", linewidth=1.3, hatch="//", label="Held-out Only (Hidden Transfer)", zorder=3)
    ax2.bar(xb, proxy_only, bottom=both_hit + held_only, width=w, color=PALETTE["red_strong"], edgecolor="black", linewidth=1.3, label="Proxy Only (Overfit Collapse)", zorder=3)
    ax2.bar(xb, both_miss, bottom=both_hit + held_only + proxy_only, width=w, color=PALETTE["neutral"], edgecolor="black", linewidth=1.3, label="Both Miss (+1u on ARO)", zorder=3)
    if np.any(unknown > 0):
        ax2.bar(xb, unknown, bottom=both_hit + held_only + proxy_only + both_miss, width=w, color="white", edgecolor="black", linewidth=1.1, linestyle="--", zorder=3)

    for xi, bh, ho, po, bm in zip(xb, both_hit, held_only, proxy_only, both_miss):
        if bh >= 10:
            ax2.text(xi, bh / 2, f"{int(bh)}", ha="center", va="center", fontsize=10.5, fontweight="bold", color="white")
        if ho >= 10:
            ax2.text(xi, bh + ho / 2, f"{int(ho)}", ha="center", va="center", fontsize=10.5, fontweight="bold", color="white")
        if po >= 10:
            ax2.text(xi, bh + ho + po / 2, f"{int(po)}", ha="center", va="center", fontsize=10.5, fontweight="bold", color="white")
        if bm >= 14:
            ax2.text(xi, bh + ho + po + bm / 2, f"{int(bm)}", ha="center", va="center", fontsize=10.0, fontweight="bold", color="#222222")

    ax2.set_title("(b) Candidate-Level Concordance (Proxy vs. large-v3)", pad=14)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(methods, fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("Requests (%)  [N = 100]")
    ax2.set_ylim(0, 118)
    ax2.set_yticks([0, 20, 40, 60, 80, 100])
    ax2.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax2.set_axisbelow(True)
    ax2.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.02), frameon=False, fontsize=9.2, columnspacing=1.0)

    fig.tight_layout(pad=1.5)
    out = Path(__file__).parent / "fig7_capacity_and_concordance"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
