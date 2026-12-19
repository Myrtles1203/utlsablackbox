"""
Run all 5 publication figure scripts in sequence.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPTS = [
    "fig1_main_nine_methods.py",
    "fig2_proxy_vs_transfer_reversal.py",
    "fig3_per_target_heatmap.py",
    "fig4_quality_vs_transfer_tradeoff.py",
    "fig5_downstream_agent_cascade.py",
]


def main() -> None:
    here = Path(__file__).parent
    for s in SCRIPTS:
        print(f"Running {s} ...")
        subprocess.run([sys.executable, str(here / s)], check=True)
    print("All figures generated successfully.")


if __name__ == "__main__":
    main()
