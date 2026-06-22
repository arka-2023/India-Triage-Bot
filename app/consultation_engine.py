from app.clinical_reasoner import clinical_reasoning
from app.doctor_priority import get_doctor_priority

def consultation_summary(
    symptom,
    disease,
    risk_score,
    history
):

    reasoning = clinical_reasoning(
        symptom,
        disease,
        risk_score
    )

    priority = get_doctor_priority(
        risk_score
    )

    return {
        "reasoning": reasoning,
        "priority": priority,
        "history": history
    }
