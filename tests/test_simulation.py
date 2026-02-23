import pandas as pd
from src.scenario_simulation import (
    simulate_dosage_adjustment,
    summarize_simulation
)


def create_test_df():
    return pd.DataFrame({
        "patient_id": [1],
        "trial_day": [1],
        "dosage_mg": [50],
        "compliance_pct": [90],
        "adverse_event_flag": [0],
        "doctor_notes": ["Stable"],
        "outcome_score": [80],
        "cohort": ["A"],
        "visit_date": ["2024-01-01"],
    })


def test_simulate_dosage_adjustment():
    df = create_test_df()
    simulated_df = simulate_dosage_adjustment(df)

    assert "simulated_dosage_mg" in simulated_df.columns
    assert "simulated_outcome_score" in simulated_df.columns


def test_summarize_simulation():
    df = create_test_df()
    simulated_df = simulate_dosage_adjustment(df)
    summary = summarize_simulation(simulated_df)

    assert isinstance(summary, dict)
    assert "mean_simulated_outcome" in summary
