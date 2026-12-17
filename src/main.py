from pathlib import Path
from results.final_summary import generate_final_summary


BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results" / "tables"


def main():
    generate_final_summary(RESULTS_DIR)

if __name__ == "__main__":
    main()
