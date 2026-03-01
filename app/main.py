from fastapi import FastAPI
from .database import engine, Base
from .routers import water
from .routers import analytics

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Smart Water Intelligence API")

app.include_router(water.router)
app.include_router(analytics.router)
