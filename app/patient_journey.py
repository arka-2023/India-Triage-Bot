from app.patient_profile import get_patient_history

def analyze_patient_journey(
    patient_id
):

    history = get_patient_history(
        patient_id
    )

    if len(history) < 2:

        return {
            "trend": "insufficient_data",
            "risk_change": 0
        }

    first_risk = history[0][4]
    latest_risk = history[-1][4]

    change = latest_risk - first_risk

    if change > 15:
        trend = "worsening"

    elif change < -15:
        trend = "improving"

    else:
        trend = "stable"

    return {
        "trend": trend,
        "risk_change": change
    }
