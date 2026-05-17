from fastapi import APIRouter

from app.schemas.flood_prediction import (
        FloodPredictionRequest, 
        FloodPredictionResponse
    )
from app.ml.inference.flood_predictor import predict_flood_risk

router = APIRouter()

@router.post('/predict/flood', response_model=FloodPredictionResponse)
async def predict_flood(request: FloodPredictionRequest):
    prediction = predict_flood_risk(request.model_dump())
    return prediction