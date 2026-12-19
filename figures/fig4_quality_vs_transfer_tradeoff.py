"""
Figure 4: Audio Quality vs. Transferability Analysis (Two-Panel).
(a) Method-level Mean SNR (dB) vs. Whisper large-v3 Hit Rate (%) across both LibriSpeech100 and VCTK100.
(b) Pair-level SNR (dB) vs. STOI distribution for UTLSA vs. ZQ-adapt on LibriSpeech100 (N=100, from data/quality_pairs.csv).
"""
from __future__ import annotations

import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from style_utils import FigureStyle, PALETTE, apply_publication_style, finalize_figure


def load_quality_pairs(csv_path: Path):
    u_snr, z_snr, u_stoi, z_stoi = [], [], [], []
    with open(csv_path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            u_snr.append(float(row["snr_db_utlsa"]))
            z_snr.append(float(row["snr_db_zq"]))
            u_stoi.append(float(row["stoi_utlsa"]))
            z_stoi.append(float(row["stoi_zq"]))
    return np.array(u_snr), np.array(z_snr), np.array(u_stoi), np.array(z_stoi)


def main() -> None:
    apply_publication_style(FigureStyle(font_size=14, axes_linewidth=2.0))

    fig, axes = plt.subplots(1, 2, figsize=(15.0, 5.4))

    # --- Panel (a): 9-method SNR vs large-v3 Hit Rate across both corpora ---
    ax = axes[0]
    methods = [
        # (name, ls_snr, ls_hit, vctk_snr, vctk_hit, color, ls_offset, vctk_offset)
        ("UTLSA",       3.15, 67,  2.23, 83, PALETTE["blue_main"],      (0.28, -2.5),  (0.28, 1.5)),
        ("Full-frame",  3.45, 38,  2.65, 80, PALETTE["blue_secondary"], (0.30,  1.5),  (0.28, -5.5)),
        ("ARO",         5.43,  7,  5.41, 31, PALETTE["red_strong"],     (0.25,  1.5),  (0.25,  1.5)),
        ("ZQ",          9.26, 18,  5.85, 29, PALETTE["teal"],           (-1.15, 3.0),  (0.28, -4.0)),
        ("WWYPF",       8.48,  9,  7.94, 16, PALETTE["violet"],         (0.22, -3.5),  (0.22,  1.8)),
        ("TimeShuffle", 6.15,  3,  5.73, 14, PALETTE["red_2"],          (0.25, -3.5),  (0.25,  1.0)),
        ("CE-sum",      4.20,  2,  3.10,  3, PALETTE["red_1"],          (0.22, -4.0),  (-1.85, 3.2)),
        ("DGWE",        0.73,  1, -0.48,  4, PALETTE["neutral_dark"],   (0.22,  2.5),  (-0.55, 4.2)),
        ("RGE",         0.90,  1, -0.30,  3, PALETTE["neutral"],        (0.22, -4.5),  (-0.55, -5.2)),
    ]

    for name, ls_s, ls_h, vt_s, vt_h, col, ls_off, vt_off in methods:
        # Connector line between the two corpora for the same method
        ax.plot([ls_s, vt_s], [ls_h, vt_h], color=col, linestyle="--", linewidth=1.3, alpha=0.55, zorder=2)
        ax.scatter(ls_s, ls_h, s=115, facecolor=col, edgecolor="black", linewidth=1.3, marker="o", zorder=4)
        ax.scatter(vt_s, vt_h, s=115, facecolor=col, edgecolor="black", linewidth=1.3, marker="D", zorder=4)

        # Label key methods cleanly without overlap
        if name in {"UTLSA", "Full-frame", "ZQ", "ARO", "WWYPF", "TimeShuffle"}:
            ax.text(ls_s + ls_off[0], ls_h + ls_off[1], f"{name}", fontsize=10.5, fontweight="bold" if name == "UTLSA" else "normal", color=col if name == "UTLSA" else "#222222")
            if name in {"UTLSA", "Full-frame", "ZQ", "ARO"}:
                ax.text(vt_s + vt_off[0], vt_h + vt_off[1], f"{name}", fontsize=10.0, fontweight="bold" if name == "UTLSA" else "normal", color=col if name == "UTLSA" else "#444444")
        elif name in {"CE-sum", "DGWE"}:
            ax.text(vt_s + vt_off[0], vt_h + vt_off[1], name, fontsize=9.5, color="#555555")

    ax.set_title("(a) Quality vs. Transferability (9 Methods, 2 Corpora)", pad=12)
    ax.set_xlabel("Mean SNR (dB, higher = cleaner)")
    ax.set_ylabel("Whisper large-v3 Exact Match (%)")
    ax.set_xlim(-1.8, 11.2)
    ax.set_ylim(-5, 93)
    ax.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax.set_axisbelow(True)

    handles_a = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor="#666666", markeredgecolor="black", markersize=8.5, label="LibriSpeech100"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor="#666666", markeredgecolor="black", markersize=8.5, label="VCTK100 (checkpoint)"),
        Line2D([0], [0], color="#666666", linestyle="--", lw=1.4, label="Same method across corpora"),
    ]
    ax.legend(handles=handles_a, loc="upper right", frameon=False, fontsize=10.5)

    # --- Panel (b): Per-pair SNR vs STOI on LibriSpeech100 (N=100) ---
    ax2 = axes[1]
    csv_path = Path(__file__).parent.parent / "results" / "2026-12-15" / "replay" / "quality_pairs.csv"
    u_snr, z_snr, u_stoi, z_stoi = load_quality_pairs(csv_path)

    ax2.scatter(
        u_snr,
        u_stoi,
        s=52,
        facecolor=PALETTE["blue_main"],
        edgecolor="white",
        linewidth=0.6,
        alpha=0.72,
        label=f"UTLSA (mean SNR {u_snr.mean():.2f} dB, STOI {u_stoi.mean():.3f})",
        zorder=3,
    )
    ax2.scatter(
        z_snr,
        z_stoi,
        s=52,
        facecolor=PALETTE["red_strong"],
        edgecolor="white",
        linewidth=0.6,
        alpha=0.72,
        marker="^",
        label=f"ZQ-adapt (mean SNR {z_snr.mean():.2f} dB, STOI {z_stoi.mean():.3f})",
        zorder=3,
    )

    # Mean crosshairs
    ax2.axvline(u_snr.mean(), color=PALETTE["blue_main"], linestyle="--", linewidth=1.6, alpha=0.8)
    ax2.axhline(u_stoi.mean(), color=PALETTE["blue_main"], linestyle="--", linewidth=1.6, alpha=0.8)
    ax2.axvline(z_snr.mean(), color=PALETTE["red_strong"], linestyle="--", linewidth=1.6, alpha=0.8)
    ax2.axhline(z_stoi.mean(), color=PALETTE["red_strong"], linestyle="--", linewidth=1.6, alpha=0.8)

    ax2.set_title("(b) Per-Pair Audio Quality (LibriSpeech100, N = 100)", pad=12)
    ax2.set_xlabel("Candidate SNR (dB)")
    ax2.set_ylabel("Objective Intelligibility (STOI)")
    ax2.set_xlim(-17, 19)
    ax2.set_ylim(0.08, 1.02)
    ax2.grid(True, linestyle=":", alpha=0.45, color="#888888", zorder=0)
    ax2.set_axisbelow(True)
    ax2.legend(loc="lower right", frameon=False, fontsize=10.5)

    fig.tight_layout(pad=1.6)
    out = Path(__file__).parent / "fig4_quality_vs_transfer_tradeoff"
    saved = finalize_figure(fig, out, formats=("pdf", "png"), dpi=300)
    print("Saved:", [str(p) for p in saved])


if __name__ == "__main__":
    main()
