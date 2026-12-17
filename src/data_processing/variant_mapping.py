import re
import pandas as pd


def extract_position(value):
    """Extract the amino-acid position from a protein substitution."""
    if pd.isna(value):
        return None

    match = re.search(r"[A-Z](\d+)[A-Z]", str(value))

    if match:
        return int(match.group(1))

    return None


def extract_amino_acids(value):
    """Extract the reference and alternate amino acids."""
    if pd.isna(value):
        return pd.Series([None, None])

    match = re.search(r"([A-Z])(\d+)([A-Z])", str(value))

    if match:
        return pd.Series([
            match.group(1),
            match.group(3)
        ])

    return pd.Series([None, None])
