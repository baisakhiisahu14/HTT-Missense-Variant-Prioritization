from pathlib import Path
import pandas as pd


def load_final_results(
    file_path="results/tables/HTT_Final_Validated_Prioritization.csv"
):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Final results file not found: {file_path}"
        )

    return pd.read_csv(file_path)


def generate_final_summary(df):
    required_columns = [
        "Final_Priority",
        "am_pathogenicity",
        "Conservation_Score",
        "Number_of_Sequences"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing summary columns: {missing}"
        )

    total_variants = len(df)

    priority_counts = (
        df["Final_Priority"]
        .value_counts(dropna=False)
        .to_dict()
    )

    high_priority_count = priority_counts.get("High", 0)
    moderate_priority_count = priority_counts.get("Moderate", 0)
    lower_priority_count = priority_counts.get("Lower", 0)

    insufficient_count = priority_counts.get(
        "Insufficient conservation evidence",
        0
    )

    summary = {
        "Total Variants": total_variants,
        "High Priority Variants": high_priority_count,
        "Moderate Priority Variants": moderate_priority_count,
        "Lower Priority Variants": lower_priority_count,
        "Insufficient Conservation Evidence": insufficient_count,
        "Mean AlphaMissense Score": round(
            pd.to_numeric(
                df["am_pathogenicity"],
                errors="coerce"
            ).mean(),
            4
        ),
        "Mean Conservation Score": round(
            pd.to_numeric(
                df["Conservation_Score"],
                errors="coerce"
            ).mean(),
            4
        )
    }

    return summary


def print_final_summary(summary):
    print("\nHTT VARIANT PRIORITIZATION SUMMARY")
    print("=" * 45)

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("=" * 45)
    print(
        "Note: Computational prioritization is not "
        "clinical pathogenicity classification."
    )


def save_final_summary(
    summary,
    output_path="results/tables/HTT_Final_Summary.csv"
):
    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    summary_df = pd.DataFrame(
        list(summary.items()),
        columns=["Metric", "Value"]
    )

    summary_df.to_csv(
        output_path,
        index=False
    )

    return output_path
