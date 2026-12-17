import pandas as pd


def assign_priority(
    df,
    alphamissense_column="AlphaMissense_Classification",
    conservation_column="Conservation_Score",
    sequence_count_column="Number_of_Sequences",
    conservation_threshold=0.8
):
    required_columns = [
        alphamissense_column,
        conservation_column,
        sequence_count_column
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing prioritization columns: {missing}"
        )

    result = df.copy()

    result[conservation_column] = pd.to_numeric(
        result[conservation_column],
        errors="coerce"
    )

    result[sequence_count_column] = pd.to_numeric(
        result[sequence_count_column],
        errors="coerce"
    )

    def determine_priority(row):
        score = row[conservation_column]
        sequence_count = row[sequence_count_column]
        classification = row[alphamissense_column]

        if (
            pd.isna(score)
            or pd.isna(sequence_count)
            or sequence_count < 2
        ):
            return "Insufficient conservation evidence"

        high_conservation = score >= conservation_threshold
        high_am = classification == "Likely pathogenic"
        intermediate_am = classification == "Ambiguous"

        if high_am and high_conservation:
            return "High"

        if high_am or (
            intermediate_am and high_conservation
        ):
            return "Moderate"

        return "Lower"

    result["Final_Priority"] = result.apply(
        determine_priority,
        axis=1
    )

    return result


def summarize_priorities(
    df,
    priority_column="Final_Priority"
):
    if priority_column not in df.columns:
        raise KeyError(
            f"Missing priority column: {priority_column}"
        )

    summary = (
        df[priority_column]
        .value_counts(dropna=False)
        .rename_axis("Priority")
        .reset_index(name="Variant_Count")
    )

    summary["Percentage"] = (
        summary["Variant_Count"]
        / len(df)
        * 100
    ).round(2)

    return summary
