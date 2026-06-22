import pandas as pd
import pickle

from sklearn.ensemble import RandomForestRegressor

df = pd.read_csv(
    "datasets/risk_dataset.csv"
)

X = df[
    [
        "age",
        "diabetes",
        "hypertension",
        "asthma",
        "symptom_count"
    ]
]

y = df["risk"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

pickle.dump(
    model,
    open(
        "models/risk_model.pkl",
        "wb"
    )
)

print("Risk Model Trained")
