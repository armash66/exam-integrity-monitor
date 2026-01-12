import numpy as np

def risk_stability(model_fn, features, n_runs=20, noise=0.05):
    """
    model_fn: function that outputs risk score
    features: numpy array of features
    """

    scores = []

    for _ in range(n_runs):
        perturbed = features * (1 + np.random.normal(0, noise, size=features.shape))
        score = model_fn(perturbed)
        scores.append(score)

    scores = np.array(scores)

    return {
        "mean_risk": scores.mean(),
        "risk_std": scores.std()
    }
