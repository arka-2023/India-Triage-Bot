from app.patient_profile import get_patient_history
from app.patient_journey import analyze_patient_journey

def doctor_dashboard(
    patient_id,
    department,
    disease,
    risk,
    priority
):

    history = get_patient_history(
        patient_id
    )

    journey = analyze_patient_journey(
        patient_id
    )

    return {
        "patient_id": patient_id,
        "department": department,
        "disease": disease,
        "risk_score": risk,
        "priority": priority,
        "history_count": len(history),
        "journey": journey
    }
