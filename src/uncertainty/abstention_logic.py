def should_abstain(risk_std, threshold=8):
    """
    If uncertainty is too high, do not flag.
    """
    return risk_std > threshold
