import numpy as np
from sklearn.ensemble import IsolationForest

# simple model for demo
model = IsolationForest(contamination=0.1)
model.fit(np.array([[10, 30], [12, 28], [11, 29]]))

def predict_anomaly(flow_rate, pressure):
    sample = np.array([[flow_rate, pressure]])
    score = model.decision_function(sample)[0]
    anomaly = model.predict(sample)[0]
    return float(score), int(anomaly)
