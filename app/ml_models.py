import pandas as pd

from sklearn.ensemble import RandomForestRegressor

model = None

def train_model():

    global model

    df = pd.read_csv(
        "datasets/triage_training.csv"
    )

    symptom_map = {
        "chest pain": 0,
        "cough": 1,
        "headache": 2
    }

    df["symptom"] = df["symptom"].map(
        symptom_map
    )

    X = df[
        [
            "symptom",
            "age",
            "diabetes",
            "hypertension",
            "asthma",
            "yes_count"
        ]
    ]

    y = df["risk"]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

def predict_risk(
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    yes_count
):
    symptom_map = {
        "chest pain": 0,
        "cough": 1,
        "headache": 2
    }

    return model.predict(
        [[
            symptom_map[symptom.lower()],
            age,
            diabetes,
            hypertension,
            asthma,
            yes_count
        ]]
    )[0]
try:
    train_model()
except:
    model = None
