def make_decision(
    individual_risk,
    collusion_score,
    uncertainty_std,
    drift_status
):
    """
    Returns: decision, explanation
    """

    # --- Hard safety rule ---
    if uncertainty_std > 8:
        return "ABSTAIN", "Model uncertainty too high"

    # --- Drift awareness ---
    if drift_status == "DRIFT":
        if individual_risk > 70 or collusion_score >= 5:
            return "REVIEW", "High risk under concept drift"

    # --- Strong evidence ---
    if collusion_score >= 8:
        return "FLAG", "Strong coordinated cheating detected"

    if individual_risk >= 80:
        return "REVIEW", "High individual anomaly score"

    # --- Default ---
    return "SAFE", "No significant risk detected"
