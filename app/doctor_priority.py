def get_doctor_priority(
    risk_score
):

    if risk_score >= 80:
        return "Immediate"

    elif risk_score >= 60:
        return "Urgent"

    elif risk_score >= 40:
        return "Moderate"

    return "Routine"
