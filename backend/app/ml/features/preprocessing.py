from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

feature_pipeline = Pipeline([
    ("scaler", StandardScaler())
])