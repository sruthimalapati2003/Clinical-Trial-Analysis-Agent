import pandas as pd


def cohort_summary(df: pd.DataFrame) -> dict:
    """
    Generate cohort-level aggregated metrics for regulatory evaluation.

    Metrics:
    - Mean outcome score (efficacy indicator)
    - Mean compliance percentage
    - Adverse event rate (%)
    - Total visit count

    Returns structured dictionary suitable for agent orchestration.
    """

    grouped = (
        df.groupby("cohort")
        .agg(
            mean_outcome_score=("outcome_score", "mean"),
            mean_compliance_pct=("compliance_pct", "mean"),
            adverse_event_rate=("adverse_event_flag", "mean"),
            total_visits=("patient_id", "count"),
        )
    )

    result = {}

    for cohort, row in grouped.iterrows():
        result[cohort] = {
            "mean_outcome_score": round(float(row["mean_outcome_score"]), 2),
            "mean_compliance_pct": round(float(row["mean_compliance_pct"]), 2),
            "adverse_event_rate_pct": round(float(row["adverse_event_rate"]) * 100, 2),
            "total_visits": int(row["total_visits"]),
        }

    return result
