"""
Figure 8: Optimization Steps vs. Held-Out Transfer Efficiency (VCTK100 Same-LR Ablation).
Directly counters the concern that multi-proxy UTLSA wins via more compute: under the same 1,500 GPU-s
budget, UTLSA runs 13.4x fewer updates than Base-only yet achieves +33 pp higher large-v3 transfer.
Exact verified values from results/2026-12-20/ablation/main_results.csv.
"""
from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=13.5, axes_linewidth=2.0))

    fig, ax = plt.subplots(1, 1, figsize=(9.8, 5.6))

    # (label, steps_mean, large_v3_hit, target_wer, color, marker, xytext_data, ha, use_leader)
    points = [
        ("UTLSA (Full, 3 proxies)",  2829, 83, 0.069, PALETTE["blue_main"],      "D", ( 1600, 94.5), "left",   True),
        ("Full-frame (3 proxies)",   2876, 76, 0.095, PALETTE["blue_secondary"], "s", ( 1600, 54.0), "left",   True),
        ("Medium-only (1 proxy)",    4106, 74, 0.192, PALETTE["green_3"],        "o", ( 6200, 75.5), "left",   True),
        ("Small-only (1 proxy)",    11984, 64, 0.208, PALETTE["green_2"],        "o", (15500, 62.0), "left",   True),
        ("Base-only (1 proxy)",     37888, 50, 0.409, PALETTE["green_1"],        "o", (20000, 32.0), "left",   True),
        ("CE-sum (3 proxies)",       2454,  4, 1.036, PALETTE["red_strong"],     "X", ( 4300,  5.5), "left",   True),
    ]

    # Connect single-proxy -> full UTLSA scaling trajectory
    traj_x = [37888, 11984, 4106, 2829]
    traj_y = [50, 64, 74, 83]
    ax.plot(traj_x, traj_y, color=PALETTE["blue_secondary"], linestyle="--", linewidth=2.0, alpha=0.65, zorder=2)

    for lbl, st, hit, wer, col, mk, (tx, ty), ha, leader in points:
        is_utlsa = "UTLSA" in lbl
        ax.scatter(
            st,
            hit,
            s=195 if is_utlsa else 140,
            facecolor=col,
            edgecolor="black",
            linewidth=1.6,
            marker=mk,
            zorder=4,
        )
        ax.annotate(
            f"{lbl}\n{st:,} steps | {hit}% | WER {wer:.2f}",
            xy=(st, hit),
            xytext=(tx, ty),
            textcoords="data",
            ha=ha,
            va="center",
            fontsize=9.8,
            fontweight="bold" if is_utlsa else "normal",
            color=PALETTE["blue_main"] if is_utlsa else "#222222",
            linespacing=1.22,
            arrowprops=dict(arrowstyle="-", color="#777777", lw=1.1, shrinkA=4, shrinkB=7) if leader else None,
            zorder=5,
        )

    # Callout box cleanly placed in the open upper-right space
    ax.annotate(
        "13.4× fewer steps than Base-only,\n+33 pp higher held-out transfer",
        xy=(3050, 84.5),
        xytext=(13500, 91.0),
        textcoords="data",
        arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55", color=PALETTE["blue_main"], lw=1.8, connectionstyle="arc3,rad=0.12"),
        fontsize=10.2,
        fontweight="bold",
        color=PALETTE["blue_main"],
        ha="left",
        va="center",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#EAF2FA", edgecolor=PALETTE["blue_main"], lw=1.2),
        zorder=6,
    )

    ax.set_xscale("log")
    ax.set_xlim(1400, 65000)
    ax.set_xticks([2000, 3000, 5000, 10000, 20000, 40000])
    ax.get_xaxis().set_major_formatter(plt.FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.set_ylim(-6, 104)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Mean Optimization Steps per Request (log scale, equal 1,500 GPU-s budget)")
    ax.set_ylabel("Whisper large-v3 Exact Match (%)")
    ax.set_title("Compute-Matched Step Efficiency (VCTK100 Same-LR Ablation)", pad=12)
    ax.grid(True, which="major", linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax.set_axisbelow(True)

    fig.tight_layout(pad=1.4)
    out = Path(__file__).parent / "fig8_steps_efficiency"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
