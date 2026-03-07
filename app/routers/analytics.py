from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from ..database import SessionLocal
from .. import models, schemas

router = APIRouter(prefix="/analytics", tags=["Analytics"])



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("", response_model=schemas.AnalyticsAnomalyResponse)
@router.get("/", response_model=schemas.AnalyticsAnomalyResponse)
def get_analytics(db: Session = Depends(get_db)):
    latest = db.query(models.WaterData).order_by(models.WaterData.timestamp.desc()).first()
    if not latest:
        return {"status": "No data", "parameter": "None", "value": 0.0}
        
    if latest.ph < 6.5 or latest.ph > 8.5:
        return {"status": "Anomaly detected", "parameter": "pH", "value": latest.ph}
    elif latest.temperature < 10 or latest.temperature > 35:
        return {"status": "Anomaly detected", "parameter": "Temperature", "value": latest.temperature}
    elif latest.turbidity > 5.0:
        return {"status": "Anomaly detected", "parameter": "Turbidity", "value": latest.turbidity}
    elif latest.conductivity > 800:
        return {"status": "Anomaly detected", "parameter": "Conductivity", "value": latest.conductivity}
    
    return {"status": "Normal", "parameter": "All", "value": 0.0}

# -------------------- SUMMARY ENDPOINT --------------------

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    total_records = db.query(models.WaterData).count()

    high_risk = db.query(models.WaterData).filter(
        models.WaterData.risk_level == "High"
    ).count()

    critical = db.query(models.WaterData).filter(
        models.WaterData.risk_level == "Critical"
    ).count()

    moderate = db.query(models.WaterData).filter(
        models.WaterData.risk_level == "Moderate"
    ).count()

    low = db.query(models.WaterData).filter(
        models.WaterData.risk_level == "Low"
    ).count()

    return {
        "total_records": total_records,
        "low_risk": low,
        "moderate_risk": moderate,
        "high_risk": high_risk,
        "critical_risk": critical
    }


# -------------------- ZONE RANKING ENDPOINT --------------------

@router.get("/zone-ranking")
def zone_ranking(db: Session = Depends(get_db)):

    results = (
        db.query(
            models.WaterData.zone_id,
            func.count(models.WaterData.id).label("total_records"),
            func.sum(
                case(
                    (models.WaterData.risk_level == "High", 1),
                    else_=0
                )
            ).label("high_risk_count")
        )
        .group_by(models.WaterData.zone_id)
        .all()
    )

    response = []

    for row in results:
        total = row.total_records
        high = row.high_risk_count or 0
        risk_percentage = (high / total) * 100 if total > 0 else 0

        response.append({
            "zone_id": row.zone_id,
            "total_records": total,
            "high_risk_count": high,
            "high_risk_percentage": round(risk_percentage, 2)
        })

    return response
@router.get("/trend")
def risk_trend(db: Session = Depends(get_db)):

    records = (
        db.query(
            models.WaterData.timestamp,
            models.WaterData.anomaly_score
        )
        .order_by(models.WaterData.timestamp)
        .all()
    )

    return [
        {
            "timestamp": r.timestamp,
            "anomaly_score": r.anomaly_score
        }
        for r in records
    ]