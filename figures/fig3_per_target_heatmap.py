"""
Figure 3: Per-Target Breakdown Across 20 Fixed Targets (LibriSpeech T1-T10 & VCTK T1-T10).
Reads directly from data/target_groups.csv and visualizes UTLSA vs. ZQ-adapt hit counts (out of 10),
transparently highlighting both consistent gains and the two counterexample targets (LS-T01, VT-T06).
"""
from __future__ import annotations

import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def load_target_groups(csv_path: Path):
    ls_u, ls_z, vt_u, vt_z = [], [], [], []
    with open(csv_path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["dataset"] == "LibriSpeech":
                ls_u.append(int(row["utlsa_hits"]))
                ls_z.append(int(row["zq_hits"]))
            elif row["dataset"] == "VCTK":
                vt_u.append(int(row["utlsa_hits"]))
                vt_z.append(int(row["zq_hits"]))
    return np.array(ls_u), np.array(ls_z), np.array(vt_u), np.array(vt_z)


def main() -> None:
    apply_publication_style(FigureStyle(font_size=14, axes_linewidth=2.0))

    csv_path = Path(__file__).parent.parent / "results" / "2026-12-15" / "target_groups.csv"
    ls_u, ls_z, vt_u, vt_z = load_target_groups(csv_path)

    # Custom publication blue colormap anchored to PALETTE["blue_main"]
    cmap = LinearSegmentedColormap.from_list(
        "utlsa_blue", ["#F7FAFC", "#C9DFEE", "#6BA3D6", PALETTE["blue_secondary"], PALETTE["blue_main"]]
    )

    fig, axes = plt.subplots(2, 1, figsize=(12.2, 6.2), gridspec_kw={"hspace": 0.78})
    t_labels = [f"T{i:02d}" for i in range(1, 11)]

    datasets = [
        (axes[0], "(a) LibriSpeech100 (UTLSA leads 8/10 targets, ties 1, trails 1: T01)", np.vstack([ls_u, ls_z, ls_u - ls_z])),
        (axes[1], "(b) VCTK100 (UTLSA leads 9/10 targets, trails 1: T06)", np.vstack([vt_u, vt_z, vt_u - vt_z])),
    ]

    for ax, title, mat in datasets:
        # Plot top 2 rows (UTLSA and ZQ hits out of 10) as heatmap
        hits_mat = mat[:2, :]
        im = ax.imshow(hits_mat, cmap=cmap, vmin=0, vmax=10, aspect="auto")

        ax.set_xticks(np.arange(10))
        ax.set_xticklabels(t_labels, fontsize=12, fontweight="bold")
        ax.set_yticks([0, 1])
        ax.set_yticklabels(["UTLSA\n(Ours)", "ZQ\n(adapt)"], fontsize=12, fontweight="bold")
        ax.set_title(title, pad=10, loc="left")

        # Restore crisp cell gridlines
        ax.spines["top"].set_visible(True)
        ax.spines["right"].set_visible(True)
        ax.set_xticks(np.arange(-0.5, 10, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, 2, 1), minor=True)
        ax.grid(which="minor", color="white", linestyle="-", linewidth=2.2)
        ax.tick_params(which="minor", bottom=False, left=False)

        for r in range(2):
            for c in range(10):
                val = int(hits_mat[r, c])
                txt_color = "white" if val >= 6 else "black"
                ax.text(c, r, f"{val}/10", ha="center", va="center", fontsize=11.5, fontweight="bold", color=txt_color)

        # Show delta row cleanly beneath x-tick labels using axis-relative y coordinate
        ax.tick_params(axis="x", pad=5)
        for c in range(10):
            diff = int(mat[2, c]) * 10  # percentage points
            color = PALETTE["blue_main"] if diff > 0 else (PALETTE["red_strong"] if diff < 0 else "#666666")
            sign = "+" if diff > 0 else ""
            ax.text(
                c,
                -0.36,
                f"{sign}{diff}%",
                ha="center",
                va="top",
                fontsize=10.5,
                fontweight="bold",
                color=color,
                transform=ax.get_xaxis_transform(),
            )
        ax.text(
            -0.68,
            -0.36,
            "Δ:",
            ha="right",
            va="top",
            fontsize=11,
            fontweight="bold",
            color="#333333",
            transform=ax.get_xaxis_transform(),
        )

    cbar = fig.colorbar(im, ax=axes, orientation="vertical", fraction=0.024, pad=0.02)
    cbar.set_label("Exact Hits (out of 10)", fontsize=12, fontweight="bold")
    cbar.set_ticks([0, 2, 4, 6, 8, 10])

    out = Path(__file__).parent / "fig3_per_target_heatmap"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
