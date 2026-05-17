import joblib
import numpy as np

model = joblib.load(
    "app/ml/models/flood_model.pkl"
)

pipeline = joblib.load(
    "app/ml/models/preprocessing.pkl"
)

FEATURE_ORDER = [
    "rainfall_mm",
    "river_level",
    "population_density",
    "elevation",
    "soil_moisture",
    "previous_floods"
]

def predict_flood_risk(features: dict):

    values = np.array([
        [features[col] for col in FEATURE_ORDER]
    ])

    transformed = pipeline.transform(values)

    probability = model.predict_proba(
        transformed
    )[0][1]

    return {
        "flood_risk_probability":
            float(probability)
    }