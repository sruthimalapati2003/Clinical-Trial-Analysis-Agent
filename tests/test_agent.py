import pandas as pd
from pathlib import Path
from src.agent.agent_core import ClinicalAgent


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


def test_agent_initialization(tmp_path):
    df = create_test_df()
    file_path = tmp_path / "test.csv"
    df.to_csv(file_path, index=False)

    agent = ClinicalAgent(file_path)

    assert agent is not None


def test_agent_basic_query(tmp_path):
    df = create_test_df()
    file_path = tmp_path / "test.csv"
    df.to_csv(file_path, index=False)

    agent = ClinicalAgent(file_path)

    response = agent.run("Summarize safety issues")

    assert response is not None
