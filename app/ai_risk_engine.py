from app.ml_models import predict_risk

def get_ai_risk(
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    answers
):
    yes_count = sum(
        1 for a in answers
        if a.lower() == "yes"
    )

    score = predict_risk(
        symptom,
        age,
        int(diabetes),
        int(hypertension),
        int(asthma),
        yes_count
    )

    return round(score)
