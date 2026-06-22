import pickle

model = pickle.load(
    open(
        "models/disease_model.pkl",
        "rb"
    )
)

def predict_disease(
    text
):

    prediction = model.predict(
        [text]
    )[0]

    probability = max(
        model.predict_proba(
            [text]
        )[0]
    )

    return {

        "disease":
        prediction,

        "confidence":
        round(
            probability * 100,
            2
        )
    }
