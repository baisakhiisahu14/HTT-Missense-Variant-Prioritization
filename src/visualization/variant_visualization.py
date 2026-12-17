
import matplotlib.pyplot as plt
import seaborn as sns


def plot_class_distribution(
    df,
    column,
    title,
    output_path=None
):
    """Plot the distribution of variant categories."""

    plt.figure(figsize=(9, 5))

    order = df[column].value_counts().index

    sns.countplot(
        data=df,
        x=column,
        order=order
    )

    plt.title(title)
    plt.xlabel(column)
    plt.ylabel("Number of Variants")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")

    plt.show()


def plot_conservation_distribution(
    df,
    column="Conservation_Score",
    output_path=None
):
    """Plot the distribution of evolutionary conservation scores."""

    plt.figure(figsize=(8, 5))

    sns.histplot(
        df[column].dropna(),
        bins=20,
        kde=True
    )

    plt.title("Distribution of Evolutionary Conservation")
    plt.xlabel("Conservation Score")
    plt.ylabel("Number of Variants")
    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")

    plt.show()
