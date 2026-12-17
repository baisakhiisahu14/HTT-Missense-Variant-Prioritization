import re
import pandas as pd


def extract_position(value):
    if pd.isna(value):
        return None

    match = re.search(r"[A-Z](\d+)[A-Z]", str(value))

    return int(match.group(1)) if match else None


def extract_amino_acids(value):
    if pd.isna(value):
        return pd.Series([None, None])

    match = re.search(r"([A-Z])(\d+)([A-Z])", str(value))

    if match:
        return pd.Series([match.group(1), match.group(3)])

    return pd.Series([None, None])


def map_variant_positions(df, protein_change_column):
    if protein_change_column not in df.columns:
        raise KeyError(f"Missing column: {protein_change_column}")

    result = df.copy()

    result["Protein_Position"] = (
        result[protein_change_column].apply(extract_position)
    )

    result[["Reference_AA", "Alternate_AA"]] = (
        result[protein_change_column].apply(extract_amino_acids)
    )

    return result
