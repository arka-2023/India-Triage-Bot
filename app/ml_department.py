import joblib

model = joblib.load(
    "models/department_model.pkl"
)

def predict_department(
    text
):
    prediction = model.predict(
        [text]
    )[0]

    confidence = max(
        model.predict_proba(
            [text]
        )[0]
    )

    return {
        "department": prediction,
        "confidence": round(
            confidence * 100,
            2
        )
    }
