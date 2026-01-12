import numpy as np
from scipy.stats import wasserstein_distance

def risk_drift(past_risks, current_risks):
    drift = wasserstein_distance(past_risks, current_risks)

    return {
        "risk_drift_score": float(drift),
        "status": "DRIFT" if drift > 10 else "STABLE"
    }
