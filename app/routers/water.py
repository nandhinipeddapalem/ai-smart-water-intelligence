from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/water/", response_model=schemas.WaterDataResponse)
def add_water_data(water: schemas.WaterDataCreate, db: Session = Depends(get_db)):
    return crud.create_water_data(db, water)
@router.get("/water/")
def get_water_data(db: Session = Depends(get_db)):
    return crud.get_all_water_data(db)