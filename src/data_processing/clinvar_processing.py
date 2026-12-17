import pandas as pd

def load_clinvar_data(file_path, sep="\t"):
    """Load ClinVar variant data."""
    return pd.read_csv(file_path, sep=sep, low_memory=False)


def filter_htt_variants(df, gene_column="GeneSymbol"):
    """Retain records associated with the HTT gene."""
    if gene_column not in df.columns:
        raise ValueError(
            f"Column '{gene_column}' not found in ClinVar dataset."
        )

    return df[
        df[gene_column].astype(str).str.contains(
            r"\bHTT\b", case=False, na=False
        )
    ].copy()


def remove_duplicates(df, subset=None):
    """Remove duplicate variant records."""
    return df.drop_duplicates(subset=subset).reset_index(drop=True)


def save_processed_data(df, output_path):
    """Save processed variant data."""
    df.to_csv(output_path, index=False)
