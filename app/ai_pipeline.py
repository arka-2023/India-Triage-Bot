from app.symptom_extractor import extract_symptoms
from app.report_storage import save_report
from app.ml_department import predict_department
from app.ml_disease import predict_disease
from app.ml_risk import predict_risk
from app.clinical_reasoner import clinical_reasoning
from app.doctor_priority import get_doctor_priority
from app.patient_profile import get_patient_history
from app.history_analyzer import analyze_history

def run_pipeline(
    patient_id,
    text,
    age,
    diabetes,
    hypertension,
    asthma
):

    symptoms = extract_symptoms(text)

    department = predict_department(
        text
    )

    disease = predict_disease(
        text
    )

    history = get_patient_history(
        patient_id
    )

    history_summary = analyze_history(
        history
    )

    risk = predict_risk(
        age,
        diabetes,
        hypertension,
        asthma,
        len(symptoms)
    )

    reasoning = clinical_reasoning(
        symptoms,
        disease,
        risk
    )

    priority = get_doctor_priority(
        risk
    )

    report = {
        "symptoms": symptoms,
        "department": department,
        "disease": disease,
        "risk": risk,
        "reasoning": reasoning,
        "priority": priority,
        "history_summary": history_summary
    }

    save_report(
        patient_id,
        report
    )

    return report

    return {
        "symptoms": symptoms,
        "department": department,
        "disease": disease,
        "risk": risk,
        "reasoning": reasoning,
        "priority": priority,
        "history_analysis": history_summary
    }
