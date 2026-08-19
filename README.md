# <PROJECT TITLE>

> Template. Replace everything in `<angle brackets>` and delete this block.
>
> **This repo is PRIVATE — the working repo.** The public release repo is built
> separately and fresh at P12. **Never flip this one to public:** git history
> goes public too, and history cannot be reliably scrubbed.

Code and results for *"<Paper Title>"*, <status>.

**Authors:** <names> · School of Computing, University of Nebraska-Lincoln

## Overview

<2–4 sentences: what problem, what approach, what was found.>

## Data

| Source | Status |
|---|---|
| <name> | <Public + link / Restricted — reason> |

<If any source is restricted: state what can and cannot be reproduced, and that
the pipeline accepts equivalently formatted substitutes.>

## Setup

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp config/local_paths.example.py config/local_paths.py   # then edit
```

`config/local_paths.py` is gitignored. Real dataset paths and real entity names
live only there.

## Pipeline

Scripts use `# %%` cell markers — open as notebooks via jupytext, or run as
plain scripts. Execute in order.

| Stage | Purpose | Runtime |
|---|---|---|
| `pipeline/01_<name>.py` | | |

`analysis/` reads only from cached artifacts and never retrains.
`analysis/restyle_figures.py` rebuilds every figure from `results/figdata/`.

## Layout

```
config/       all knobs, no logic. local_paths.py gitignored
src/          importable library. No side effects on import
pipeline/     numbered stages, each runnable standalone
analysis/     reads cache only. Never trains
ablations/    reviewer-anticipation experiments
diagnostics/  scripts that check whether a result is real
archive/      superseded scripts + README saying what each superseded
data/         README only — the map to the data, never the data
tools/        apply_handoff.py, preflight.py, schedule.py
docs/         planning trail + handoffs/
results/      metrics/ · figures/ · figdata/ (one JSON per figure)
paper/        main.tex, references.bib, versions/
```

## Design notes

<Non-obvious choices and why — anything a future reader might "simplify"
without knowing the reason.>

## Reproducibility

<Seeds; what is and isn't bit-reproducible; any configuration known unstable.>

## Citation

```bibtex
@inproceedings{<key>,
  title = {<title>}, author = {<authors>},
  booktitle = {<venue>}, year = {<year>}
}
```
