def drift_alerts(feature_drift, behavior_drift):
    alerts = []

    if feature_drift["psi"] > 0.25:
        alerts.append("High feature drift detected")

    if behavior_drift["mean_shift"] > 10:
        alerts.append("Behavior pattern shift detected")

    return alerts
