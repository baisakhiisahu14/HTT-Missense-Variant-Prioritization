import pandas as pd


def run_sensitivity_analysis(
    df,
    alphamissense_column="am_pathogenicity",
    conservation_column="Conservation_Score",
    sequence_count_column="Number_of_Sequences",
    alphamissense_thresholds=None,
    conservation_thresholds=None
):
    if alphamissense_thresholds is None:
        alphamissense_thresholds = [
            0.50,
            0.564,
            0.60,
            0.70
        ]

    if conservation_thresholds is None:
        conservation_thresholds = [
            0.70,
            0.80,
            0.90,
            0.95
        ]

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
            f"Missing sensitivity analysis columns: {missing}"
        )

    data = df.copy()

    data[alphamissense_column] = pd.to_numeric(
        data[alphamissense_column],
        errors="coerce"
    )

    data[conservation_column] = pd.to_numeric(
        data[conservation_column],
        errors="coerce"
    )

    data[sequence_count_column] = pd.to_numeric(
        data[sequence_count_column],
        errors="coerce"
    )

    results = []

    for am_threshold in alphamissense_thresholds:
        for conservation_threshold in conservation_thresholds:

            valid = (
                data[alphamissense_column].notna()
                & data[conservation_column].notna()
                & data[sequence_count_column].ge(2)
            )

            high_priority = (
                valid
                & data[alphamissense_column].gt(am_threshold)
                & data[conservation_column].ge(
                    conservation_threshold
                )
            )

            results.append({
                "AlphaMissense_Threshold": am_threshold,
                "Conservation_Threshold": conservation_threshold,
                "High_Priority_Count": int(
                    high_priority.sum()
                ),
                "Valid_Variant_Count": int(valid.sum())
            })

    return pd.DataFrame(results)


def save_sensitivity_results(df, output_path):
    from pathlib import Path

    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(output_path, index=False)

    return output_path
