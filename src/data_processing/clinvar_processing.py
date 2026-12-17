from pathlib import Path
import pandas as pd


def load_clinvar_data(file_path, sep="\t"):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(
        file_path,
        sep=sep,
        dtype=str,
        low_memory=False
    )


def filter_htt_variants(df, gene_column="GeneSymbol"):
    if gene_column not in df.columns:
        raise KeyError(f"Missing column: {gene_column}")

    result = df.copy()

    result[gene_column] = (
        result[gene_column]
        .astype("string")
        .str.strip()
    )

    return result.loc[
        result[gene_column].str.contains(
            r"(^|\|)HTT($|\|)",
            case=False,
            na=False,
            regex=True
        )
    ].copy()


def remove_duplicates(df, subset=None):
    return (
        df.drop_duplicates(subset=subset)
        .reset_index(drop=True)
    )


def save_processed_data(df, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(output_path, index=False)

    return output_path
