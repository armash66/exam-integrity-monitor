import numpy as np
from scipy.stats import entropy
from scipy.stats import wasserstein_distance

def psi(expected, actual, bins=10):
    expected_perc, _ = np.histogram(expected, bins=bins)
    actual_perc, _ = np.histogram(actual, bins=bins)

    expected_perc = expected_perc / len(expected)
    actual_perc = actual_perc / len(actual)

    psi_value = np.sum(
        (actual_perc - expected_perc) *
        np.log((actual_perc + 1e-6) / (expected_perc + 1e-6))
    )
    return float(psi_value)


def kl_divergence(past, current, bins=10):
    p, _ = np.histogram(past, bins=bins, density=True)
    q, _ = np.histogram(current, bins=bins, density=True)
    return entropy(p + 1e-6, q + 1e-6)


def wasserstein(past, current):
    return float(wasserstein_distance(past, current))
