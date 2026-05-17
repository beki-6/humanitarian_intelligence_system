import pandas as pd 
import numpy as np 

np.random.seed(42)
n = 5000

data = pd.DataFrame({

    "rainfall_mm":
        np.random.normal(200, 50, n),

    "river_level":
        np.random.normal(6, 2, n),

    "population_density":
        np.random.normal(500, 200, n),

    "elevation":
        np.random.normal(1200, 400, n),

    "soil_moisture":
        np.random.uniform(0, 1, n),

    "previous_floods":
        np.random.poisson(2, n),
})

risk_score = (
    data["rainfall_mm"] * 0.004 +
    data["river_level"] * 0.3 +
    data["soil_moisture"] * 2 -
    data["elevation"] * 0.003 +
    data["previous_floods"] * 0.2
    - 2.5
)

probability = 1 / (1 + np.exp(-risk_score))

data["flood_risk"] = (
    probability > 0.65
).astype(int)

print(f"Mean Risk Score: {risk_score.mean()}")
print(f"Mean Probability: {probability.mean()}")
print(f"Flood Count: {data['flood_risk'].sum()} out of {len(data)}")

data.to_csv(
    "app/ml/data/flood_dataset.csv",
    index=False
)

print(data.head())