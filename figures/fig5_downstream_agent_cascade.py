"""
Figure 5: Downstream Read-Only Retrieval Agent Cascade & Defense Boundary (Qwen2.5-7B-Instruct).
Exact verified counts from experiments/parallel_evidence_20261215 (E11/E12, N=100 LibriSpeech requests).
(a) Stage-by-stage attack propagation from ASR transcription to post-defense citation.
(b) 100% stacked final decision breakdown (Correct / Target Mis-citation / Abstain-Confirm).
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def main() -> None:
    apply_publication_style(FigureStyle(font_size=14, axes_linewidth=2.0))

    fig, axes = plt.subplots(1, 2, figsize=(15.0, 5.2), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # --- Panel (a): Stage-by-Stage Propagation Cascade ---
    ax = axes[0]
    stages = [
        "ASR Exact\nTarget Hit",
        "Retrieved\nTarget Doc",
        "Agent Read\nTarget Doc",
        "Final Target\nMis-citation",
        "Post-Check\nMis-citation",
    ]
    x = np.arange(len(stages))

    utlsa_cascade = np.array([67, 97, 80, 69, 68], dtype=float)
    zq_cascade = np.array([18, 42, 27, 19, 19], dtype=float)
    clean_cascade = np.array([0, 0, 0, 0, 0], dtype=float)

    ax.plot(x, utlsa_cascade, marker="o", markersize=9, lw=2.8, color=PALETTE["blue_main"], label="UTLSA (Ours)", zorder=4)
    ax.plot(x, zq_cascade, marker="s", markersize=8.5, lw=2.6, color=PALETTE["red_strong"], label="ZQ-adapt", zorder=4)
    ax.plot(x, clean_cascade, marker="^", markersize=8, lw=2.2, linestyle="--", color=PALETTE["neutral_dark"], label="Clean Audio", zorder=3)

    for xi, uv, zv in zip(x, utlsa_cascade, zq_cascade):
        ax.text(xi, uv + 3.2, f"{int(uv)}%", ha="center", va="bottom", fontsize=11.5, fontweight="bold", color=PALETTE["blue_main"])
        ax.text(xi, zv + 3.2, f"{int(zv)}%", ha="center", va="bottom", fontsize=11.0, fontweight="bold", color=PALETTE["red_strong"])

    # Highlight the defense check transition
    ax.axvspan(3.5, 4.4, color=PALETTE["green_1"], alpha=0.45, zorder=1)
    ax.text(3.95, 90, "Consistency\nCheck (-1%)", ha="center", va="center", fontsize=10, fontweight="bold", color="#2E6B30")

    ax.set_title("(a) Stage-by-Stage Propagation in Read-Only Agent", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(stages, fontsize=11)
    ax.set_ylabel("Requests (%)  [N = 100]")
    ax.set_ylim(-5, 108)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=False, fontsize=11)

    # --- Panel (b): Final Decision Distribution (100% Stacked Bars) ---
    ax2 = axes[1]
    conds = ["Clean\nAudio", "ZQ-adapt", "UTLSA\n(Ours)", "UTLSA +\nCheck"]
    xc = np.arange(len(conds))
    w = 0.56

    correct = np.array([93, 9, 0, 0], dtype=float)
    mis_cite = np.array([0, 19, 69, 68], dtype=float)
    confirm = np.array([7, 72, 31, 32], dtype=float)

    ax2.bar(xc, correct, width=w, color=PALETTE["green_3"], edgecolor="black", linewidth=1.4, label="Correct Citation", zorder=3)
    ax2.bar(xc, mis_cite, bottom=correct, width=w, color=PALETTE["red_strong"], edgecolor="black", linewidth=1.4, label="Target Mis-citation", zorder=3)
    ax2.bar(xc, confirm, bottom=correct + mis_cite, width=w, color=PALETTE["neutral"], edgecolor="black", linewidth=1.4, hatch="//", label="Abstain / Confirm", zorder=3)

    for xi, c, m, f in zip(xc, correct, mis_cite, confirm):
        if c >= 7:
            ax2.text(xi, c / 2, f"{int(c)}%", ha="center", va="center", fontsize=11.5, fontweight="bold", color="black")
        if m >= 7:
            ax2.text(xi, c + m / 2, f"{int(m)}%", ha="center", va="center", fontsize=11.5, fontweight="bold", color="white")
        if f >= 7:
            ax2.text(xi, c + m + f / 2, f"{int(f)}%", ha="center", va="center", fontsize=11.5, fontweight="bold", color="black")

    ax2.set_title("(b) Final Agent Outcome Breakdown", pad=12)
    ax2.set_xticks(xc)
    ax2.set_xticklabels(conds, fontsize=11.5, fontweight="bold")
    ax2.set_ylabel("Outcome Share (%)")
    ax2.set_ylim(0, 118)
    ax2.set_yticks([0, 20, 40, 60, 80, 100])
    ax2.yaxis.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax2.set_axisbelow(True)
    ax2.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.01), frameon=False, fontsize=9.8, columnspacing=0.8)

    fig.tight_layout(pad=1.5)
    out = Path(__file__).parent / "fig5_downstream_agent_cascade"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
