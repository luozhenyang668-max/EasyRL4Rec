"""Cross-platform helpers for locating project data directories."""

import os
from pathlib import Path


DATA_ROOT_ENV_VAR = "EASYRL4REC_DATA_ROOT"


def get_project_root() -> Path:
    """Return the EasyRL4Rec repository root."""
    return Path(__file__).resolve().parents[3]


def get_data_root() -> Path:
    """Return the configured data root, or ``<project root>/data``."""
    configured_root = os.environ.get(DATA_ROOT_ENV_VAR)
    if configured_root:
        return Path(configured_root).expanduser()
    return get_project_root() / "data"


def get_dataset_root(dataset_name: str) -> Path:
    """Return the directory for ``dataset_name`` below the data root."""
    return get_data_root() / dataset_name
