import pickle

model = pickle.load(
    open(
        "models/risk_model.pkl",
        "rb"
    )
)

def predict_risk(
    age,
    diabetes,
    hypertension,
    asthma,
    symptom_count
):

    score = model.predict(
        [[
            age,
            int(diabetes),
            int(hypertension),
            int(asthma),
            symptom_count
        ]]
    )[0]

    return round(score)
