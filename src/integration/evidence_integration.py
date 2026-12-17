import pandas as pd


def integrate_alphamissense_conservation(
    variants_df,
    alphamissense_df,
    conservation_df,
    variant_column="protein_variant",
    alphamissense_variant_column="protein_variant",
    position_column="Position",
    conservation_position_column="Human_Position"
):
    required_variant_columns = [
        variant_column,
        position_column
    ]

    required_am_columns = [
        alphamissense_variant_column,
        "am_pathogenicity",
        "AlphaMissense_Classification"
    ]

    required_conservation_columns = [
        conservation_position_column,
        "Conservation_Score",
        "Number_of_Sequences"
    ]

    for column in required_variant_columns:
        if column not in variants_df.columns:
            raise KeyError(f"Missing variant column: {column}")

    for column in required_am_columns:
        if column not in alphamissense_df.columns:
            raise KeyError(f"Missing AlphaMissense column: {column}")

    for column in required_conservation_columns:
        if column not in conservation_df.columns:
            raise KeyError(f"Missing conservation column: {column}")

    variants = variants_df.copy()
    alphamissense = alphamissense_df.copy()
    conservation = conservation_df.copy()

    variants[position_column] = pd.to_numeric(
        variants[position_column],
        errors="coerce"
    )

    conservation[conservation_position_column] = pd.to_numeric(
        conservation[conservation_position_column],
        errors="coerce"
    )

    integrated = variants.merge(
        alphamissense,
        left_on=variant_column,
        right_on=alphamissense_variant_column,
        how="left"
    )

    integrated = integrated.merge(
        conservation,
        left_on=position_column,
        right_on=conservation_position_column,
        how="left"
    )

    return integrated


def validate_integrated_data(df):
    required_columns = [
        "am_pathogenicity",
        "AlphaMissense_Classification",
        "Conservation_Score",
        "Number_of_Sequences"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise KeyError(
            f"Missing integrated evidence columns: {missing}"
        )

    return {
        "total_variants": len(df),
        "missing_alphamissense": int(
            df["am_pathogenicity"].isna().sum()
        ),
        "missing_conservation": int(
            df["Conservation_Score"].isna().sum()
        ),
        "insufficient_sequence_support": int(
            (
                pd.to_numeric(
                    df["Number_of_Sequences"],
                    errors="coerce"
                ) < 2
            ).sum()
        )
    }
