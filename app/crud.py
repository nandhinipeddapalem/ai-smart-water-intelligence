from sqlalchemy.orm import Session
from . import models
from .ml.anomaly import predict_anomaly

def create_water_data(db: Session, water):
    score, anomaly = predict_anomaly(water.flow_rate, water.pressure)

    # Risk classification logic
    if score > 0.05:
        risk = "Low"
    elif score > 0:
        risk = "Moderate"
    elif score > -0.05:
        risk = "High"
    else:
        risk = "Critical"

    db_data = models.WaterData(
        zone_id=water.zone_id,
        flow_rate=water.flow_rate,
        pressure=water.pressure,
        anomaly_score=score,
        risk_level=risk
    )

    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data