def clinical_reasoning(
    symptoms,
    disease,
    risk
):

    reasoning = []

    reasoning.append(
        f"Symptoms identified: {', '.join(symptoms)}"
    )

    reasoning.append(
        f"Most likely disease: {disease}"
    )

    reasoning.append(
        f"Predicted risk score: {risk}"
    )

    if risk >= 80:
        reasoning.append(
            "Immediate intervention recommended."
        )

    elif risk >= 60:
        reasoning.append(
            "Urgent specialist consultation advised."
        )

    else:
        reasoning.append(
            "Routine consultation recommended."
        )

    return reasoning
