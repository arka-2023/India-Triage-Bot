def generate_report(
    patient_id,
    age,
    symptom,
    department,
    risk_score,
    severity,
    diseases,
    tests,
    history=None,
    reasoning=None,
    priority=None
):

    return {

        "patient_id":
        patient_id,

        "age":
        age,

        "chief_complaint":
        symptom,

        "department":
        department,

        "risk_score":
        risk_score,

        "severity":
        severity,

        "possible_diseases":
        diseases,

        "recommended_tests":
        tests,

        "clinical_reasoning":
        reasoning,

        "medical_history":
        history,

        "doctor_priority":
        priority,

        "patient_journey":
        journey,

        "triage_summary": {
            "department_recommendation": department,
            "predicted_condition": diseases,
            "clinical_priority": priority,
            "risk_level": severity
        },
    }
