import numpy as np
from concept_drift import risk_drift

past = np.random.normal(30, 10, 500)
current = np.random.normal(55, 15, 500)

print(risk_drift(past, current))
