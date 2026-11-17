"""
One place for every file path, so notebooks never hard-code folders.

Usage in a notebook:
    from nudge.paths import RAW_DIR, FIGURES_DIR
"""

from pathlib import Path

# This file lives at src/nudge/paths.py, so the repo root is three folders up.
REPO_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = REPO_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

MYBPMYLIFE_DIR = RAW_DIR / "myBPmyLife"                 # unzipped CSVs
MYBPMYLIFE_REPO_DIR = RAW_DIR / "MRT_myBPmyLife"        # dictionary, R notebooks
HEARTSTEPS_DIR = RAW_DIR / "HeartStepsV1" / "data_files"

FIGURES_DIR = REPO_ROOT / "reports" / "figures"
