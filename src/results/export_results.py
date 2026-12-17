from pathlib import Path
import pandas as pd


def rank_high_priority_variants(
    variants,
    output_path
):
    high_priority = variants[
        variants["Computational_Priority"]
        == "High computational priority"
    ].copy()

    high_priority = high_priority.sort_values(
        by=["Mean_AM_Score", "Conservation_Score"],
        ascending=False
    )

    high_priority.insert(
        0,
        "Rank",
        range(1, len(high_priority) + 1)
    )

    columns = [
        "Rank",
        "ClinVar_HGVS",
        "AlphaMissense_Position",
        "Mean_AM_Score",
        "Conservation_Score",
        "Germline classification",
        "Germline review status"
    ]

    ranked = high_priority[columns]

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    ranked.to_csv(output_path, index=False)

    return ranked


def export_results_workbook(
    base_path,
    output_filename="HTT_Major_Project_Results.xlsx"
):
    base_path = Path(base_path)

    files = {
        "All_Variants": "HTT_Final_Prioritized_Variants.csv",
        "Top_Candidates": "HTT_Top_48_Prioritized_Variants.csv",
        "Conservation": "HTT_Mammalian_Conservation_Final.csv",
        "Sensitivity": "HTT_Priority_Sensitivity_Analysis.csv",
        "ClinVar_Comparison": "HTT_Priority_ClinVar_Comparison.csv"
    }

    output_path = base_path / output_filename

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for sheet, filename in files.items():
            path = base_path / filename

            if path.exists():
                data = pd.read_csv(path)
                data.to_excel(
                    writer,
                    sheet_name=sheet,
                    index=False
                )

    return output_path
