"""Real paths and real entity names. Copy to local_paths.py (GITIGNORED).

Nothing in this file may ever be committed. Codenames used in tracked source
(ISP_A, NET_1, ...) resolve to real names ONLY here.
"""

DATA_ROOT = "/path/to/data"

PATHS = {
    # "dataset_key": f"{DATA_ROOT}/...",
}

# Codename -> real entity. Local reporting only. Never written to anything
# under results/ or paper/.
ENTITY_NAMES = {
    # "ISP_A": "<real provider name>",
}
