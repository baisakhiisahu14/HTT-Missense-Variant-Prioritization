import pandas as pd

def classify_alphamissense(score):
    if pd.isna(score):
        return "Unknown"

    if score < 0.34:
        return "AM_LB"

    if score > 0.564:
        return "AM_LP"

    return "AM_AMB"

def process_alphamissense(df, score_column="am_pathogenicity"):
    if score_column not in df.columns:
        raise KeyError(f"Missing column: {score_column}")

    result = df.copy()

    result["AM_Class"] = (
        result[score_column].apply(classify_alphamissense)
    )

    return result


def summarize_alphamissense(df, class_column="AM_Class"):
    counts = df[class_column].value_counts(dropna=False)

    percentages = (
        df[class_column]
        .value_counts(normalize=True, dropna=False)
        .mul(100)
    )

    return pd.DataFrame({
        "Count": counts,
        "Percentage": percentages
    })
