def generate_explanation(
    symptom,
    severity,
    department,
    answers
):

    reasons = []

    if symptom.lower() == "chest pain":
        reasons.append(
            "Patient reported chest pain."
        )

    if symptom.lower() == "cough":
        reasons.append(
            "Patient reported respiratory symptoms."
        )

    if symptom.lower() == "headache":
        reasons.append(
            "Patient reported neurological symptoms."
        )

    yes_count = 0

    for answer in answers:
        if answer.lower() == "yes":
            yes_count += 1

    if yes_count > 0:
        reasons.append(
            f"{yes_count} high-risk responses detected."
        )

    reasons.append(
        f"Severity assessed as {severity}."
    )

    reasons.append(
        f"Recommended department: {department}."
    )

    return reasons
