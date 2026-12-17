
import pandas as pd


def classify_alphamissense(score):
    """
    Classify an AlphaMissense score using the thresholds
    adopted in the project.
    """
    if pd.isna(score):
        return "Unknown"

    if score < 0.34:
        return "Likely Benign"

    if score > 0.564:
        return "Likely Pathogenic"

    return "Ambiguous"


def summarize_alphamissense(df, score_column="am_pathogenicity"):
    """Add AlphaMissense classifications to a dataframe."""

    if score_column not in df.columns:
        raise ValueError(
            f"Column '{score_column}' not found."
        )

    result = df.copy()

    result["AM_Classification"] = (
        result[score_column].apply(classify_alphamissense)
    )

    return result


def get_alphamissense_summary(
    df,
    classification_column="AM_Classification"
):
    """Return counts and percentages for each classification."""

    counts = df[classification_column].value_counts(
        dropna=False
    )

    percentages = (
        df[classification_column]
        .value_counts(normalize=True, dropna=False)
        .mul(100)
    )

    return pd.DataFrame({
        "Count": counts,
        "Percentage": percentages
    })
