import re
import pandas as pd


AMINO_ACID_CODES = {
    "Ala": "A",
    "Arg": "R",
    "Asn": "N",
    "Asp": "D",
    "Cys": "C",
    "Gln": "Q",
    "Glu": "E",
    "Gly": "G",
    "His": "H",
    "Ile": "I",
    "Leu": "L",
    "Lys": "K",
    "Met": "M",
    "Phe": "F",
    "Pro": "P",
    "Ser": "S",
    "Thr": "T",
    "Trp": "W",
    "Tyr": "Y",
    "Val": "V",
}


def parse_protein_change(protein_change):
    if pd.isna(protein_change):
        return None

    protein_change = str(protein_change).strip()

    three_letter_match = re.search(
        r"p\.?([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})",
        protein_change
    )

    if three_letter_match:
        ref_aa, position, alt_aa = three_letter_match.groups()

        if ref_aa not in AMINO_ACID_CODES:
            return None

        if alt_aa not in AMINO_ACID_CODES:
            return None

        return {
            "Reference_AA": AMINO_ACID_CODES[ref_aa],
            "Position": int(position),
            "Alternate_AA": AMINO_ACID_CODES[alt_aa],
        }

    one_letter_match = re.search(
        r"p\.?([A-Z])(\d+)([A-Z])",
        protein_change
    )

    if one_letter_match:
        ref_aa, position, alt_aa = one_letter_match.groups()

        return {
            "Reference_AA": ref_aa,
            "Position": int(position),
            "Alternate_AA": alt_aa,
        }

    return None


def add_protein_change_features(
    df,
    protein_column="Protein change"
):
    if protein_column not in df.columns:
        raise KeyError(
            f"Missing protein change column: {protein_column}"
        )

    result = df.copy()

    parsed = result[protein_column].apply(
        parse_protein_change
    )

    result["Reference_AA"] = parsed.apply(
        lambda value: value["Reference_AA"]
        if value is not None else None
    )

    result["Position"] = parsed.apply(
        lambda value: value["Position"]
        if value is not None else pd.NA
    )

    result["Alternate_AA"] = parsed.apply(
        lambda value: value["Alternate_AA"]
        if value is not None else None
    )

    result["Position"] = result["Position"].astype("Int64")

    return result


def create_variant_id(df):
    required_columns = [
        "Reference_AA",
        "Position",
        "Alternate_AA",
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing required columns: {missing}"
        )

    result = df.copy()

    result["Variant_ID"] = (
        result["Reference_AA"].astype("string")
        + result["Position"].astype("string")
        + result["Alternate_AA"].astype("string")
    )

    return result
