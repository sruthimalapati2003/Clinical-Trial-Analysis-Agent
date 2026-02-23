import pandas as pd
from pathlib import Path


REQUIRED_COLUMNS = [
    "patient_id",
    "trial_day",
    "dosage_mg",
    "compliance_pct",
    "adverse_event_flag",
    "doctor_notes",
    "outcome_score",
    "cohort",
    "visit_date",
]


def load_data(csv_path: str | Path) -> pd.DataFrame:
    """
    Load clinical trial dataset and validate schema.

    Parameters
    ----------
    csv_path : str or Path
        Path to the clinical trial CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded and validated dataset.

    Raises
    ------
    FileNotFoundError
        If CSV file does not exist.
    ValueError
        If required columns are missing.
    """
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found at: {csv_path}")

    df = pd.read_csv(csv_path)

    missing_cols = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    return df
