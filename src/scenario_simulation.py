import pandas as pd


def simulate_dosage_adjustment(
    df: pd.DataFrame,
    dosage_increase_mg: int = 25,
    outcome_gain_per_25mg: float = 2.0,
    max_outcome_score: float = 100.0
) -> pd.DataFrame:
    """
    Simulate effect of dosage increase on outcome score.

    NOTE:
    - Based on simplified linear assumptions.
    - Intended for exploratory demonstration only.
    - Does not represent validated pharmacodynamic modeling.
    """

    simulated_df = df.copy()

    # Increase dosage
    simulated_df["simulated_dosage_mg"] = (
        simulated_df["dosage_mg"] + dosage_increase_mg
    )

    # Linear improvement assumption
    improvement_factor = dosage_increase_mg / 25
    outcome_increase = improvement_factor * outcome_gain_per_25mg

    # Update outcome score with cap
    simulated_df["simulated_outcome_score"] = (
        simulated_df["outcome_score"] + outcome_increase
    ).clip(upper=max_outcome_score)

    return simulated_df


def summarize_simulation(simulated_df: pd.DataFrame) -> dict:
    """
    Generate summarized projection results for reporting.

    Returns structured dictionary suitable for agent orchestration
    and FDA-style summary generation.
    """

    return {
        "mean_original_outcome": round(
            float(simulated_df["outcome_score"].mean()), 2
        ),
        "mean_simulated_outcome": round(
            float(simulated_df["simulated_outcome_score"].mean()), 2
        ),
        "mean_original_dosage": round(
            float(simulated_df["dosage_mg"].mean()), 2
        ),
        "mean_simulated_dosage": round(
            float(simulated_df["simulated_dosage_mg"].mean()), 2
        )
    }
