import pandas as pd
import pytest
from pathlib import Path
from src.data_loader import load_data


def create_valid_dataframe():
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


def test_load_valid_csv(tmp_path):
    df = create_valid_dataframe()
    file_path = tmp_path / "valid.csv"
    df.to_csv(file_path, index=False)

    loaded_df = load_data(file_path)

    assert isinstance(loaded_df, pd.DataFrame)
    assert set(df.columns).issubset(set(loaded_df.columns))


def test_missing_columns(tmp_path):
    df = pd.DataFrame({"patient_id": [1]})
    file_path = tmp_path / "invalid.csv"
    df.to_csv(file_path, index=False)

    with pytest.raises(ValueError):
        load_data(file_path)
