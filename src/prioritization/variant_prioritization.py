
import pandas as pd


def assign_priority(am_class, conservation_class):
    """
    Assign a computational priority using the project's
    AlphaMissense and conservation decision framework.
    """

    decision_table = {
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

    if pd.isna(conservation_class):
        missing_rules = {
            "AM_LP": "Tier 2",
            "AM_AMB": "Tier 3",
            "AM_LB": "Tier 4"
        }
        return missing_rules.get(am_class, "Insufficient Evidence")

    return decision_table.get(
        (am_class, conservation_class),
        "Insufficient Evidence"
    )


def prioritize_variants(df):
    """Apply the prioritization framework to all variants."""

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
    """Summarize the number and percentage of variants per tier."""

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
