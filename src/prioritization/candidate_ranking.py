import pandas as pd


PRIORITY_ORDER = {
    "High": 0,
    "Moderate": 1,
    "Lower": 2,
    "Insufficient conservation evidence": 3
}


def rank_candidates(
    df,
    priority_column="Final_Priority",
    score_column="am_pathogenicity",
    conservation_column="Conservation_Score"
):
    required_columns = [
        priority_column,
        score_column,
        conservation_column
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing candidate ranking columns: {missing}"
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

    result["_Priority_Order"] = (
        result[priority_column]
        .map(PRIORITY_ORDER)
        .fillna(len(PRIORITY_ORDER))
    )

    result = result.sort_values(
        by=[
            "_Priority_Order",
            score_column,
            conservation_column
        ],
        ascending=[
            True,
            False,
            False
        ],
        na_position="last"
    )

    result = result.drop(
        columns=["_Priority_Order"]
    )

    result = result.reset_index(drop=True)

    result.insert(
        0,
        "Candidate_Rank",
        range(1, len(result) + 1)
    )

    return result


def get_top_candidates(
    df,
    top_n=48,
    priority_column="Final_Priority"
):
    if top_n <= 0:
        raise ValueError("top_n must be greater than zero.")

    if priority_column not in df.columns:
        raise KeyError(
            f"Missing priority column: {priority_column}"
        )

    high_priority = df.loc[
        df[priority_column] == "High"
    ].copy()

    return high_priority.head(top_n)
