import pandas as pd


DECISION_TABLE = {
    ("AM_LP", "High"): "Tier 1",
    ("AM_LP", "Moderate"): "Tier 2",
    ("AM_LP", "Low"): "DISC",
    ("AM_AMB", "High"): "Tier 2",
    ("AM_AMB", "Moderate"): "Tier 3",
    ("AM_AMB", "Low"): "Tier 4",
    ("AM_LB", "High"): "DISC",
    ("AM_LB", "Moderate"): "Tier 4",
    ("AM_LB", "Low"): "Tier 4"
}

MISSING_CONSERVATION_RULES = {
    "AM_LP": "Tier 2",
    "AM_AMB": "Tier 3",
    "AM_LB": "Tier 4"
}


def assign_priority(am_class, conservation_class):
    if pd.isna(am_class) or am_class not in MISSING_CONSERVATION_RULES:
        return "Insufficient Evidence"

    if pd.isna(conservation_class):
        return MISSING_CONSERVATION_RULES[am_class]

    return DECISION_TABLE.get(
        (am_class, conservation_class),
        "Insufficient Evidence"
    )


def prioritize_variants(df):
    required_columns = ["AM_Class", "Conservation_Class"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise KeyError(f"Missing columns: {missing_columns}")

    result = df.copy()

    result["Priority_Tier"] = result.apply(
        lambda row: assign_priority(
            row["AM_Class"],
            row["Conservation_Class"]
        ),
        axis=1
    )

    return result


def summarize_priorities(df):
    counts = df["Priority_Tier"].value_counts(dropna=False)

    percentages = (
        df["Priority_Tier"]
        .value_counts(normalize=True, dropna=False)
        .mul(100)
    )

    return pd.DataFrame({
        "Count": counts,
        "Percentage": percentages
    })
