"""Rebuild every paper figure from results/figdata/ — no pipeline, no GPU.

Used at P10 (print) and P17 (talk). This is what the figdata rule bought.

    python analysis/restyle_figures.py --profile print
"""

# %%
import argparse
import json
from pathlib import Path

from src.plotting import setup, save_figure   # noqa: F401

FIGDATA = Path("results/figdata")


def load_all() -> dict:
    return {p.stem: json.loads(p.read_text()) for p in FIGDATA.glob("*.json")}


# %%
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", default="print",
                    choices=["print", "screen", "talk"])
    args = ap.parse_args()

    setup(args.profile)
    figdata = load_all()
    print(f"loaded {len(figdata)} figures: {sorted(figdata)}")

    # One cell per figure below. Each redraws from figdata[<name>] only.
    # Never import from pipeline/ here.
