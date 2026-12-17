from pathlib import Path
import pandas as pd


AM_PATHOGENICITY_BENIGN = 0.34
AM_PATHOGENICITY_PATHOGENIC = 0.564


def load_alphamissense_data(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"AlphaMissense file not found: {file_path}"
        )

    return pd.read_csv(
        file_path,
        sep="\t",
        low_memory=False
    )


def classify_alphamissense(score):
    if pd.isna(score):
        return "Unknown"

    score = float(score)

    if score < AM_PATHOGENICITY_BENIGN:
        return "Likely benign"

    if score > AM_PATHOGENICITY_PATHOGENIC:
        return "Likely pathogenic"

    return "Ambiguous"


def process_alphamissense(
    df,
    score_column="am_pathogenicity",
    protein_column="uniprot_id",
    variant_column="protein_variant",
    target_protein="P42858"
):
    required_columns = [
        score_column,
        protein_column,
        variant_column
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing AlphaMissense columns: {missing}"
        )

    result = df.copy()

    result[score_column] = pd.to_numeric(
        result[score_column],
        errors="coerce"
    )

    result[protein_column] = (
        result[protein_column]
        .astype("string")
        .str.strip()
    )

    result[variant_column] = (
        result[variant_column]
        .astype("string")
        .str.strip()
    )

    result = result.loc[
        result[protein_column] == target_protein
    ].copy()

    result = result.dropna(
        subset=[score_column, variant_column]
    )

    result = (
        result.groupby(variant_column, as_index=False)
        .agg({score_column: "mean"})
    )

    result["AlphaMissense_Classification"] = (
        result[score_column].apply(
            classify_alphamissense
        )
    )

    return result


def save_alphamissense_data(df, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(output_path, index=False)

    return output_path
