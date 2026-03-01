from pydantic import BaseModel
from datetime import datetime

class WaterDataCreate(BaseModel):
    zone_id: str
    flow_rate: float
    pressure: float

class WaterDataResponse(BaseModel):
    id: int
    zone_id: str
    flow_rate: float
    pressure: float
    anomaly_score: float
    risk_level: str
    timestamp: datetime

    class Config:
        from_attributes = True
