from pathlib import Path

from src.results.final_summary import (
    load_final_results,
    generate_final_summary,
    print_final_summary,
    save_final_summary
)


def main():
    results_path = Path(
        "results/tables/HTT_Final_Validated_Prioritization.csv"
    )

    if not results_path.exists():
        raise FileNotFoundError(
            "Final prioritization results are missing. "
            "Run the analysis pipeline first."
        )

    results = load_final_results(results_path)

    summary = generate_final_summary(results)

    print_final_summary(summary)

    summary_path = save_final_summary(summary)

    print(f"\nSummary saved to: {summary_path}")


if __name__ == "__main__":
    main()
