from pathlib import Path
import pandas as pd


def export_final_results(
    df,
    output_directory="results/tables",
    filename="HTT_Final_Validated_Prioritization.csv"
):
    output_directory = Path(output_directory)
    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = output_directory / filename

    df.to_csv(
        output_path,
        index=False
    )

    return output_path


def export_priority_summary(
    df,
    output_directory="results/tables"
):
    if "Final_Priority" not in df.columns:
        raise KeyError(
            "Missing required column: Final_Priority"
        )

    summary = (
        df["Final_Priority"]
        .value_counts(dropna=False)
        .rename_axis("Final_Priority")
        .reset_index(name="Variant_Count")
    )

    summary["Percentage"] = (
        summary["Variant_Count"]
        / len(df)
        * 100
    ).round(2)

    output_directory = Path(output_directory)
    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        output_directory / "HTT_Priority_Summary.csv"
    )

    summary.to_csv(
        output_path,
        index=False
    )

    return output_path


def export_top_candidates(
    df,
    output_directory="results/tables",
    top_n=48
):
    if "Final_Priority" not in df.columns:
        raise KeyError(
            "Missing required column: Final_Priority"
        )

    if "am_pathogenicity" not in df.columns:
        raise KeyError(
            "Missing required column: am_pathogenicity"
        )

    if "Conservation_Score" not in df.columns:
        raise KeyError(
            "Missing required column: Conservation_Score"
        )

    candidates = df.loc[
        df["Final_Priority"] == "High"
    ].copy()

    candidates["am_pathogenicity"] = pd.to_numeric(
        candidates["am_pathogenicity"],
        errors="coerce"
    )

    candidates["Conservation_Score"] = pd.to_numeric(
        candidates["Conservation_Score"],
        errors="coerce"
    )

    candidates = candidates.sort_values(
        by=[
            "am_pathogenicity",
            "Conservation_Score"
        ],
        ascending=[False, False],
        na_position="last"
    ).head(top_n)

    output_directory = Path(output_directory)
    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        output_directory / "HTT_Top_High_Priority_Candidates.csv"
    )

    candidates.to_csv(
        output_path,
        index=False
    )

    return output_path
