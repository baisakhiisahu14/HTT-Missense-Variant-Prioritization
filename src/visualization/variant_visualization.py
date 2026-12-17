from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_priority_distribution(
    df,
    priority_column="Final_Priority",
    output_path=None
):
    if priority_column not in df.columns:
        raise KeyError(
            f"Missing priority column: {priority_column}"
        )

    counts = (
        df[priority_column]
        .value_counts()
        .reindex(
            [
                "High",
                "Moderate",
                "Lower",
                "Insufficient conservation evidence"
            ],
            fill_value=0
        )
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    counts.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("HTT Variant Computational Priority Distribution")
    ax.set_xlabel("Computational Priority")
    ax.set_ylabel("Number of Variants")
    ax.tick_params(axis="x", rotation=25)

    fig.tight_layout()

    if output_path is not None:
        output_path = Path(output_path)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )
        fig.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

    plt.close(fig)


def plot_alphamissense_distribution(
    df,
    score_column="am_pathogenicity",
    output_path=None
):
    if score_column not in df.columns:
        raise KeyError(
            f"Missing AlphaMissense score column: {score_column}"
        )

    scores = pd.to_numeric(
        df[score_column],
        errors="coerce"
    ).dropna()

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.hist(
        scores,
        bins=30,
        edgecolor="black"
    )

    ax.axvline(
        0.34,
        linestyle="--",
        label="Likely benign threshold"
    )

    ax.axvline(
        0.564,
        linestyle="--",
        label="Likely pathogenic threshold"
    )

    ax.set_title("AlphaMissense Score Distribution")
    ax.set_xlabel("AlphaMissense Pathogenicity Score")
    ax.set_ylabel("Number of Variants")
    ax.legend()

    fig.tight_layout()

    if output_path is not None:
        output_path = Path(output_path)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )
        fig.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

    plt.close(fig)


def plot_score_vs_conservation(
    df,
    score_column="am_pathogenicity",
    conservation_column="Conservation_Score",
    priority_column="Final_Priority",
    output_path=None
):
    required_columns = [
        score_column,
        conservation_column,
        priority_column
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing plotting columns: {missing}"
        )

    result = df.copy()

    result[score_column] = pd.to_numeric(
        result[score_column],
        errors="coerce"
    )

    result[conservation_column] = pd.to_numeric(
        result[conservation_column],
        errors="coerce"
    )

    result = result.dropna(
        subset=[
            score_column,
            conservation_column
        ]
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    for priority, group in result.groupby(priority_column):
        ax.scatter(
            group[score_column],
            group[conservation_column],
            label=priority,
            alpha=0.7
        )

    ax.set_title("AlphaMissense Score vs Evolutionary Conservation")
    ax.set_xlabel("AlphaMissense Pathogenicity Score")
    ax.set_ylabel("Conservation Score")
    ax.legend(title="Computational Priority")

    fig.tight_layout()

    if output_path is not None:
        output_path = Path(output_path)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )
        fig.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

    plt.close(fig)
