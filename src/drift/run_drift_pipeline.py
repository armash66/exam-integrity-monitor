import pandas as pd
import numpy as np

from .feature_drift import psi, wasserstein
from .behavior_drift import behavior_shift
from .concept_drift import risk_drift
from .drift_alerts import drift_alerts


def run_drift_pipeline(past_df, current_df, past_risks, current_risks):
    drift_report = {}

    # --- FEATURE DRIFT ---
    drift_report["feature_drift"] = {
        "time_psi": psi(
            past_df["time_spent_seconds"],
            current_df["time_spent_seconds"]
        ),
        "time_wasserstein": wasserstein(
            past_df["time_spent_seconds"],
            current_df["time_spent_seconds"]
        )
    }

    # --- BEHAVIOR DRIFT ---
    drift_report["behavior_drift"] = behavior_shift(
        past_risks,
        current_risks
    )

    # --- CONCEPT DRIFT ---
    drift_report["concept_drift"] = risk_drift(
        past_risks,
        current_risks
    )

    # --- ALERTS ---
    drift_report["alerts"] = drift_alerts(
        feature_drift={"psi": drift_report["feature_drift"]["time_psi"]},
        behavior_drift=drift_report["behavior_drift"]
    )

    return drift_report


# --------------------------------------------------
# STANDALONE TEST (SAFE)
# --------------------------------------------------
if __name__ == "__main__":
    df = pd.read_csv("data/raw/exam_attempts.csv")

    past = df.sample(frac=0.5, random_state=1)
    current = df.sample(frac=0.5, random_state=2)

    past_risks = np.random.normal(30, 10, len(past))
    current_risks = np.random.normal(55, 15, len(current))

    report = run_drift_pipeline(
        past, current, past_risks, current_risks
    )

    print("\n=== DRIFT REPORT ===")
    for k, v in report.items():
        print(f"{k}: {v}")
