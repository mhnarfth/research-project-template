"""Single source of truth. All knobs, no logic.

RULES
  1. No literal number with meaning appears anywhere outside this file.
  2. Anything derivable is DERIVED, never duplicated. Two independently
     hardcoded twins WILL silently disagree and produce plausible-but-wrong
     figures. This has happened before.
  3. config_signature() is written alongside every cached artifact and checked
     on load, so caches from different settings are detected, not reused.
"""

import hashlib
import json
from pathlib import Path

from local_paths import PATHS  # gitignored

# --- paths -------------------------------------------------------------
OUTPUT_ROOT = Path("outputs")
CACHE_DIR = OUTPUT_ROOT / "cache"
METRICS_DIR = Path("results/metrics")
FIGURES_DIR = Path("results/figures")
FIGDATA_DIR = Path("results/figdata")

# --- experiment knobs --------------------------------------------------
SEEDS = [42, 43, 44, 45, 46]

# --- derived -----------------------------------------------------------
# Pattern: compute, never duplicate.
# TOTAL_BUDGET = ROUNDS * LOCAL_EPOCHS

# --- loader mode -------------------------------------------------------
# "real" | "public_only" | "synthetic"
# public_only and synthetic exist so an outside evaluator can run the pipeline.
# Decide these at P06 — retrofitting means rewriting the loader.
LOADER_MODE = "real"


def config_signature() -> str:
    """Hash of every setting that affects cached artifacts."""
    payload = {
        "seeds": SEEDS,
        "loader_mode": LOADER_MODE,
        # add every knob that changes results
    }
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()[:12]


def verify_paths() -> None:
    for name, p in PATHS.items():
        if not Path(p).exists():
            raise FileNotFoundError(f"{name}: {p}")
