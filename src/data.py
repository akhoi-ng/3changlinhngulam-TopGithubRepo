"""Shared paths and helpers for loading the data and reporting row counts."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "repositories.csv"
CLEAN_PATH = ROOT / "data" / "processed" / "repositories_clean.pkl"


def load_clean():
    """Load the cleaned dataset saved by notebook 01 (section 2.7)."""
    if not CLEAN_PATH.exists():
        raise FileNotFoundError(
            f"{CLEAN_PATH.relative_to(ROOT)} not found. "
            "Run notebooks/01_collection_exploration.ipynb first to create it."
        )
    return pd.read_pickle(CLEAN_PATH)


def report_rows(df, step, n_before=None):
    """Print the shape of df after a step; with n_before, also print how many rows changed."""
    line = f"{step:<50} {df.shape[0]:,} rows x {df.shape[1]} columns"
    if n_before is not None:
        line += f" ({df.shape[0] - n_before:+,} rows)"
    print(line)
