from contextlib import asynccontextmanager
from app.db.init_db import init_db
from fastapi import FastAPI

from app.api.flood_prediction import router as prediction_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    lifespan=lifespan,
    title="Humanitarian AI Platform",
    version="1.0.0"
)

# Register API routes
app.include_router(prediction_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Platform running"}