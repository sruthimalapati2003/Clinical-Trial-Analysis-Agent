import pandas as pd
from src.cohort_analysis import cohort_summary


def create_test_df():
    return pd.DataFrame({
        "patient_id": [1, 2],
        "trial_day": [1, 1],
        "dosage_mg": [50, 60],
        "compliance_pct": [90, 85],
        "adverse_event_flag": [0, 1],
        "doctor_notes": ["Stable", "Headache"],
        "outcome_score": [80, 75],
        "cohort": ["A", "B"],
        "visit_date": ["2024-01-01", "2024-01-01"],
    })


def test_cohort_summary_output():
    df = create_test_df()
    result = cohort_summary(df)

    assert isinstance(result, dict)
    assert "A" in result
    assert "B" in result
    assert "mean_outcome_score" in result["A"]
