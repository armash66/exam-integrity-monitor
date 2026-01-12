import numpy as np


def answer_similarity(a1, a2):
    return float(np.mean(a1 == a2))


def timing_similarity(t1, t2):
    mean1 = np.mean(t1)
    mean2 = np.mean(t2)

    if max(mean1, mean2) == 0:
        return 0.0

    return float(1 - abs(mean1 - mean2) / max(mean1, mean2))


def combined_similarity(answers1, answers2, times1, times2, alpha=0.7):
    return float(
        alpha * answer_similarity(answers1, answers2)
        + (1 - alpha) * timing_similarity(times1, times2)
    )
