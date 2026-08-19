"""Figure styling and the single write path for every figure.

STANDING RULE 1: every figure writes results/figdata/<name>.json alongside its
PDF, and that JSON must be sufficient to redraw the figure with NO access to
models, caches, or the pipeline. That is what lets figures be restyled for
print (P10) and for projection (P17) without touching the GPU.

ASCII ONLY in all figure text. matplotlib's PDF backend renders en/em dashes
visually but silently drops them from the embedded text layer, breaking search,
copy, and publisher full-text indexing.
"""

import json

import matplotlib.pyplot as plt

from config.config import FIGDATA_DIR, FIGURES_DIR

# --- style profiles ----------------------------------------------------
# Every knob lives here. Nothing hardcoded below.
PROFILES = {
    "print": dict(dpi=300, font_size=9, label_size=9, tick_size=8,
                  legend_size=8, line_width=1.2, fig_w=5.4, fig_h=3.4),
    "screen": dict(dpi=150, font_size=11, label_size=11, tick_size=10,
                   legend_size=10, line_width=1.5, fig_w=7.0, fig_h=4.0),
    "talk": dict(dpi=200, font_size=18, label_size=18, tick_size=16,
                 legend_size=16, line_width=3.0, fig_w=10.0, fig_h=5.6),
}

PALETTE = {}          # semantic names -> colors. Never arbitrary.
SHOW_TITLES = True    # off for the paper, on for drafts


def setup(profile: str = "print") -> dict:
    p = PROFILES[profile]
    plt.rcParams.update({
        "axes.unicode_minus": False,          # the important one
        "figure.dpi": p["dpi"] // 2,
        "savefig.dpi": p["dpi"],
        "savefig.bbox": "tight",
        "font.size": p["font_size"],
        "axes.labelsize": p["label_size"],
        "xtick.labelsize": p["tick_size"],
        "ytick.labelsize": p["tick_size"],
        "legend.fontsize": p["legend_size"],
        "lines.linewidth": p["line_width"],
    })
    return p


def save_figure(fig, name: str, figdata: dict) -> None:
    """The ONLY path by which a figure is written.

    figdata must contain everything needed to redraw this figure from scratch.
    If it doesn't, restyling later will require rerunning the pipeline.
    """
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    FIGDATA_DIR.mkdir(parents=True, exist_ok=True)

    fig.savefig(FIGURES_DIR / f"{name}.pdf")
    (FIGDATA_DIR / f"{name}.json").write_text(
        json.dumps(figdata, indent=2, default=str), encoding="utf-8"
    )
    plt.close(fig)
    print(f"saved {name}.pdf + figdata/{name}.json")
