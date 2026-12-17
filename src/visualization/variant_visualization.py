from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_sensitivity_heatmap(
    sensitivity_path,
    output_path
):
    sensitivity = pd.read_csv(sensitivity_path)

    pivot = sensitivity.pivot(
        index="AM_Threshold",
        columns="Conservation_Threshold",
        values="High_Priority_Count"
    )

    plt.figure(figsize=(9, 6))

    sns.heatmap(
        pivot,
        annot=True,
        fmt=".0f",
        cmap="YlOrRd",
        linewidths=0.5
    )

    plt.title(
        "Sensitivity Analysis of HTT Variant Prioritization",
        fontsize=14
    )
    plt.xlabel("Conservation Threshold")
    plt.ylabel("AlphaMissense Threshold")
    plt.tight_layout()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.savefig(output_path, dpi=300)
    plt.show()


def plot_alphamissense_distribution(
    variants_path,
    output_path
):
    df = pd.read_csv(variants_path)

    plt.figure(figsize=(9, 5))

    plt.hist(
        df["Mean_AM_Score"].dropna(),
        bins=30,
        edgecolor="black"
    )

    plt.axvline(
        0.564,
        linestyle="--",
        label="AlphaMissense threshold (0.564)"
    )

    plt.xlabel("AlphaMissense Pathogenicity Score")
    plt.ylabel("Number of Variants")
    plt.title("Distribution of AlphaMissense Scores in HTT Variants")
    plt.legend()
    plt.tight_layout()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.savefig(output_path, dpi=300)
    plt.show()


def plot_alphamissense_vs_conservation(
    variants_path,
    output_path
):
    df = pd.read_csv(variants_path)

    plt.figure(figsize=(9, 6))

    for category, group in df.groupby("Computational_Priority"):
        plt.scatter(
            group["Mean_AM_Score"],
            group["Conservation_Score"],
            label=category,
            alpha=0.75
        )

    plt.axvline(0.564, linestyle="--")
    plt.axhline(0.90, linestyle="--")

    plt.xlabel("AlphaMissense Pathogenicity Score")
    plt.ylabel("Evolutionary Conservation Score")
    plt.title("AlphaMissense vs Evolutionary Conservation in HTT Variants")
    plt.legend()
    plt.tight_layout()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.savefig(output_path, dpi=300)
    plt.show()
