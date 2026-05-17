import joblib #optimized for saving and loading large Python objects that contain big numerical arrays
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

from backend.app.ml.features.preprocessing import (
    feature_pipeline
)

df = pd.read_csv(
    "app/ml/data/flood_dataset.csv"
)

X = df.drop(columns=["flood_risk"])
y = df["flood_risk"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

X_train_scaled = feature_pipeline.fit_transform(X_train)
X_test_scaled = feature_pipeline.transform(X_test)

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    class_weight="balanced",
    random_state=42
)

model.fit(X_train_scaled, y_train)

predictions = model.predict(X_test_scaled)

print(classification_report(
    y_test,
    predictions
))

joblib.dump(
    model,
    "app/ml/models/flood_model.pkl"
)

joblib.dump(
    feature_pipeline,
    "app/ml/models/preprocessing.pkl"
)