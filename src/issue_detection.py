import pandas as pd


def detect_non_compliance(
    df: pd.DataFrame,
    compliance_threshold: float = 80.0
) -> pd.DataFrame:
    """
    Detect visits with low medication compliance.

    Rule:
    compliance_pct < compliance_threshold
    """
    return df[df["compliance_pct"] < compliance_threshold].copy()


def detect_adverse_events(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect visits where adverse events were recorded.

    Rule:
    adverse_event_flag == 1
    """
    return df[df["adverse_event_flag"] == 1].copy()


def detect_inefficacy(
    df: pd.DataFrame,
    outcome_threshold: float = 65.0
) -> pd.DataFrame:
    """
    Detect potential treatment inefficacy.

    Rule:
    outcome_score < outcome_threshold
    """
    return df[df["outcome_score"] < outcome_threshold].copy()


def generate_issue_summary(df: pd.DataFrame) -> dict:
    """
    Generate aggregated safety and compliance summary
    suitable for regulatory reporting.

    Returns structured dictionary instead of raw DataFrames.
    """

    non_compliance_df = detect_non_compliance(df)
    adverse_df = detect_adverse_events(df)
    inefficacy_df = detect_inefficacy(df)

    return {
        "total_records": int(len(df)),
        "non_compliance_count": int(len(non_compliance_df)),
        "adverse_event_count": int(len(adverse_df)),
        "inefficacy_count": int(len(inefficacy_df)),
        "non_compliance_rate_pct": round(len(non_compliance_df) / len(df) * 100, 2),
        "adverse_event_rate_pct": round(len(adverse_df) / len(df) * 100, 2),
        "inefficacy_rate_pct": round(len(inefficacy_df) / len(df) * 100, 2),
    }
