def explain_prediction(
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    answers
):
    reasons = []

    if age >= 60:
        reasons.append(
            "Advanced age increased predicted risk."
        )

    if diabetes:
        reasons.append(
            "Diabetes contributed to risk."
        )

    if hypertension:
        reasons.append(
            "Hypertension contributed to risk."
        )

    if asthma:
        reasons.append(
            "Asthma contributed to risk."
        )

    yes_count = sum(
        1 for a in answers
        if a.lower() == "yes"
    )

    if yes_count > 0:
        reasons.append(
            f"{yes_count} high-risk responses detected."
        )

    return reasons
