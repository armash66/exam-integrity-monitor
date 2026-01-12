import pandas as pd
import numpy as np

from baseline.behavior_model import BehaviorBaseline
from anomaly.individual_detector import IndividualCheatingDetector
from graph.build_graph import build_similarity_graph
from graph.community_detection import detect_communities
from graph.collusion_score import compute_collusion_scores
from drift.run_drift_pipeline import run_drift_pipeline
from decision.decision_engine import make_decision


def run_pipeline():
    print("\n=== EXAM INTEGRITY PIPELINE STARTED ===")

    # 1️⃣ Load data
    df = pd.read_csv("data/raw/exam_attempts.csv")

    # 2️⃣ Baseline
    baseline = BehaviorBaseline(df)
    student_profile = baseline.student_behavior_profile()

    # 3️⃣ Individual risk
    detector = IndividualCheatingDetector(student_profile)
    detector.compute_z_scores()
    detector.isolation_forest_scores()
    risk_df = detector.compute_risk_score()

    risk_map = dict(zip(risk_df.student_id, risk_df.risk_score))

    # 4️⃣ Group cheating
    G = build_similarity_graph(df)
    communities = detect_communities(G)
    collusion_scores = compute_collusion_scores(G, communities)

    # 5️⃣ Drift detection (simulated for now)
    past = df.sample(frac=0.5, random_state=1)
    current = df.sample(frac=0.5, random_state=2)

    past_risks = np.random.normal(30, 10, len(past))
    current_risks = np.random.normal(55, 15, len(current))

    drift_report = run_drift_pipeline(
        past, current, past_risks, current_risks
    )

    drift_status = drift_report["concept_drift"]["status"]

    # 6️⃣ Final decisions
    decisions = []

    for student_id in student_profile.student_id:
        decision, reason = make_decision(
            individual_risk=risk_map.get(student_id, 0),
            collusion_score=collusion_scores.get(student_id, 0),
            uncertainty_std=3.0,
            drift_status=drift_status
        )

        decisions.append({
            "student_id": int(student_id),
            "decision": decision,
            "reason": reason,
            "individual_risk": float(risk_map.get(student_id, 0)),
            "collusion_score": int(collusion_scores.get(student_id, 0))
        })

    decision_df = pd.DataFrame(decisions)

    # 🔥 FIXED SORTING — SHOW INTERESTING CASES
    priority = {"FLAG": 3, "REVIEW": 2, "SAFE": 1, "ABSTAIN": 0}
    decision_df["priority"] = decision_df["decision"].map(priority)

    print("\n=== FINAL DECISIONS (MOST SUSPICIOUS FIRST) ===")
    print(
        decision_df
        .sort_values(
            ["priority", "collusion_score", "individual_risk"],
            ascending=False
        )
        .drop(columns=["priority"])
        .head(15)
    )
    return decision_df

if __name__ == "__main__":
    run_pipeline()
