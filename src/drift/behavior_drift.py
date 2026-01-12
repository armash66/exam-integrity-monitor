import numpy as np

def behavior_shift(past_scores, current_scores):
    mean_shift = np.abs(
        np.mean(current_scores) - np.mean(past_scores)
    )

    variance_shift = np.abs(
        np.var(current_scores) - np.var(past_scores)
    )

    return {
        "mean_shift": float(mean_shift),
        "variance_shift": float(variance_shift)
    }