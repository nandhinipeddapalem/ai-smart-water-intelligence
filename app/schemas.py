from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class WaterDataCreate(BaseModel):
    ph: float
    temperature: float
    turbidity: float
    conductivity: float
    zone_id: Optional[str] = "Zone-1"

class WaterDataResponse(BaseModel):
    id: int
    zone_id: str
    ph: float
    temperature: float
    turbidity: float
    conductivity: float
    anomaly_score: float
    risk_level: str
    timestamp: datetime

    class Config:
        from_attributes = True

class AnalyticsAnomalyResponse(BaseModel):
    status: str
    parameter: str
    value: float
