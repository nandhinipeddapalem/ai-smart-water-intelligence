from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from .database import Base

class WaterData(Base):
    __tablename__ = "water_data"

    id = Column(Integer, primary_key=True, index=True)
    zone_id = Column(String, index=True)
    flow_rate = Column(Float)
    pressure = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)
    anomaly_score = Column(Float, default=0.0)
    risk_level = Column(String, default="Low")