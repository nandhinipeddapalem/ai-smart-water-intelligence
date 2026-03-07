import numpy as np
from sklearn.ensemble import IsolationForest

# Train a simple model for anomaly detection using Isolation Forest
# Realistic normal ranges: ph(6.5-8.5), temp(15-30), tur(0-5), cond(200-800)
X_train = np.array([
    [7.0, 25.0, 2.0, 400.0],
    [7.5, 22.0, 1.5, 450.0],
    [7.2, 26.0, 3.0, 500.0],
    [6.8, 20.0, 2.5, 300.0],
    [8.0, 28.0, 4.0, 600.0],
    [7.1, 24.0, 1.8, 420.0]
])

model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X_train)

def predict_anomaly(ph, temperature, turbidity, conductivity):
    sample = np.array([[ph, temperature, turbidity, conductivity]])
    score = model.decision_function(sample)[0]
    anomaly = model.predict(sample)[0]
    return float(score), int(anomaly)
