def calculate_confidence(
    symptom,
    answers
):
    yes_count = sum(
        1 for a in answers
        if a.lower() == "yes"
    )

    confidence = min(
        50 + yes_count * 20,
        95
    )

    return confidence
