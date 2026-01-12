import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from scipy.stats import zscore


class IndividualCheatingDetector:
    """
    Detects suspicious individual exam behavior using
    statistical anomalies + Isolation Forest.
    """

    def __init__(self, student_profile_df: pd.DataFrame):
        self.df = student_profile_df.copy()

        self.model = IsolationForest(
            n_estimators=100,
            contamination=0.1,
            random_state=42
        )

    def compute_z_scores(self):
        """
        Compute Z-scores for time and accuracy.
        """
        self.df["z_time"] = zscore(self.df["avg_time"])
        self.df["z_accuracy"] = zscore(self.df["accuracy"])
        return self.df

    def isolation_forest_scores(self):
        """
        Fit Isolation Forest and detect anomalies.
        """
        features = self.df[["avg_time", "accuracy"]]
        self.df["if_label"] = self.model.fit_predict(features)
        self.df["if_anomaly"] = (self.df["if_label"] == -1).astype(int)
        return self.df

    def compute_risk_score(self):
        """
        Combine multiple signals into a single risk score (0–100).
        """
        self.df["risk_score"] = (
            (-self.df["z_time"]).clip(lower=0) * 30 +
            (self.df["z_accuracy"]).clip(lower=0) * 30 +
            self.df["if_anomaly"] * 40
        ).clip(0, 100)

        return self.df.sort_values("risk_score", ascending=False)


# --------------------------------------------------
# STANDALONE RUN (ONLY FOR TESTING / DEBUG)
# --------------------------------------------------
if __name__ == "__main__":
    print("Running Individual Cheating Detector (standalone)...")

    df = pd.read_csv("data/raw/exam_attempts.csv")

    # Build student behavior profile
    student_profile = (
        df.groupby("student_id")
        .agg(
            avg_time=("time_spent_seconds", "mean"),
            accuracy=("is_correct", "mean"),
            questions=("question_id", "count")
        )
        .reset_index()
    )

    detector = IndividualCheatingDetector(student_profile)
    detector.compute_z_scores()
    detector.isolation_forest_scores()
    results = detector.compute_risk_score()

    print("\nTop 10 riskiest students:")
    print(
        results[["student_id", "avg_time", "accuracy", "risk_score"]]
        .head(10)
    )
