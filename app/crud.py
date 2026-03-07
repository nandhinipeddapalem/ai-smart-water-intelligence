from sqlalchemy.orm import Session
from . import models
from .ml.anomaly import predict_anomaly

def create_water_data(db: Session, water):
    score, anomaly = predict_anomaly(
        water.ph, water.temperature, water.turbidity, water.conductivity
    )

    # Risk classification logic
    if anomaly == -1:
        risk = "Critical" if score < -0.1 else "High"
    else:
        risk = "Low" if score > 0.05 else "Moderate"

    db_data = models.WaterData(
        zone_id=water.zone_id,
        ph=water.ph,
        temperature=water.temperature,
        turbidity=water.turbidity,
        conductivity=water.conductivity,
        anomaly_score=score,
        risk_level=risk
    )

    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

def get_all_water_data(db: Session, limit: int = 100):
    return db.query(models.WaterData).order_by(models.WaterData.timestamp.desc()).limit(limit).all()