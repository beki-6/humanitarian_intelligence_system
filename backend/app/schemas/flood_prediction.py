from pydantic import BaseModel

class FloodPredictionRequest(BaseModel):

    rainfall_mm: float
    river_level: float
    population_density: float
    elevation: float
    soil_moisture: float
    previous_floods: int

class FloodPredictionResponse(BaseModel):

    flood_risk_probability: float