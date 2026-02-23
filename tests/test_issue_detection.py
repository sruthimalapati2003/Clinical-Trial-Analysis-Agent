import pandas as pd
from src.issue_detection import (
    detect_non_compliance,
    detect_adverse_events,
    detect_inefficacy,
    generate_issue_summary
)


def create_test_df():
    return pd.DataFrame({
        "patient_id": [1, 2, 3],
        "trial_day": [1, 1, 1],
        "dosage_mg": [50, 60, 70],
        "compliance_pct": [70, 90, 85],
        "adverse_event_flag": [1, 0, 0],
        "doctor_notes": ["Headache", "Stable", "Stable"],
        "outcome_score": [60, 80, 90],
        "cohort": ["A", "A", "B"],
        "visit_date": ["2024-01-01"] * 3,
    })


def test_detect_non_compliance():
    df = create_test_df()
    result = detect_non_compliance(df)
    assert len(result) == 1


def test_detect_adverse_events():
    df = create_test_df()
    result = detect_adverse_events(df)
    assert len(result) == 1


def test_detect_inefficacy():
    df = create_test_df()
    result = detect_inefficacy(df)
    assert len(result) == 1


def test_generate_issue_summary_structure():
    df = create_test_df()
    summary = generate_issue_summary(df)

    assert isinstance(summary, dict)
    assert "non_compliance_rate_pct" in summary
    assert "adverse_event_rate_pct" in summary
    assert "inefficacy_rate_pct" in summary
