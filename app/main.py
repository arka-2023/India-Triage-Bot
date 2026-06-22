import sqlite3
from fastapi import FastAPI
from app.speech_engine import speech_to_text
from app.ai_pipeline import run_pipeline
from app.doctor_dashboard import doctor_dashboard
from app.patient_journey import (
    analyze_patient_journey
)
from app.doctor_priority import (
    get_doctor_priority
)
from app.nlp_engine import (
     extract_clinical_information
)
from app.context_engine import (
    build_context
)
from app.clinical_reasoner import (
    clinical_reasoning
)
from app.consultation_engine import (
    consultation_summary
)
from app.patient_profile import (
    get_patient_history
)
from app.symptom_extractor import extract_symptoms
from app.report_storage import save_report
from app.ml_department import  predict_department
from app.report_generator import generate_report
from app.history_engine import save_history
from app.test_recommender import recommend_tests
from fastapi import UploadFile
from app.speech import speech_to_text
from app.analytics import get_analytics
from app.history import get_history
from app.language_engine import normalize_symptom
from app.confidence_engine import calculate_confidence
from app.disease_summary import summarize_disease
from app.ai_risk_engine import get_ai_risk
from app.storage import save_result
from app.database import init_db
from app.disease_predictor import predict_diseases
from app.explanation_engine import generate_explanation
from app.emergency_rules import check_emergency
from app.risk_engine import calculate_risk, get_severity
from app.triage import get_department
from app.tree_engine import (
    get_first_question,
    get_next_node
)
from app.models import (
    QuestionResponse,
    StartTriageResponse,
    SymptomRequest,
    TriageResponse,
    AnswerRequest,
    AnswerResponse
)
from app.question_tree import TRIAGE_TREE
from app.session_manager import (
    create_session,
    get_session,
    update_session
)

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def home():
    return {"message": "India Triage Bot Running"}

@app.post("/triage", response_model=TriageResponse)
def triage(data: SymptomRequest):

    symptom = normalize_symptom(
        data.symptom
    )
    department = get_department(
        symptom
    )
    return {
        "symptom": data.symptom,
        "department": department
    }

@app.post("/start-triage", response_model=StartTriageResponse)
def start_triage(data: SymptomRequest):

    symptom = normalize_symptom(
        data.symptom
    )
    print("INPUT =", data.symptom)
    print("Normalized =", symptom)
    if symptom not in TRIAGE_TREE:
        return {
            "session_id": "unknown",
            "question": "Please describe your symptoms in more detail."
        }
    tree = TRIAGE_TREE[symptom]
    session_id = create_session(
        symptom,
        data.age,

        data.diabetes,
        data.hypertension,
        data.asthma,

        tree
    )
    return {
        "session_id": session_id,
        "question": tree["question"]
    }

@app.post("/answer", response_model=AnswerResponse)
def answer_question(data: AnswerRequest):
    session = get_session(data.session_id)
    if session is None:
        return {
            "department": "Invalid Answer"
        }
    current_node = session["current_node"]

    session["answers"].append(data.answer)

    next_node = get_next_node(
        current_node,
        data.answer
    )

    if next_node is None:
        return {
            "department": "Invalid Answer"
        }
    if isinstance(next_node, str):
        emergency = check_emergency(
            session["symptom"],
            session["answers"]
        )
        if emergency:
            diseases = predict_diseases(
                session["symptom"],
                session["age"],
                session["diabetes"],
                session["hypertension"],
                session["asthma"],
                session["answers"]
            )	
            explanation = [
                "Emergency symptoms detected.",
                "Immediate medical attention is recommended.",
                f"Primary symptom reported: {session['symptom']}"
            ]

            confidence = calculate_confidence(
                session["symptom"],
                session["answers"]
            )

            summary = summarize_disease(
                diseases
            )

            recommended_tests = recommend_tests(
                diseases
            )

            save_result(
                data.session_id,
                session["symptom"],
                session["age"],
                session["diabetes"],
                session["hypertension"],
                session["asthma"],
                "Emergency",
                100,
                "Critical"
            )

            return {
                "department": "Emergency",
                "risk_score": 100,
                "severity": "Critical",
                "confidence": confidence,
                "explanation": explanation,
                "possible_diseases": diseases,
                "disease_summary": summary,
                "recommended_tests": recommended_tests
            }

        rule_score, reasons = calculate_risk(
            session["symptom"],
            session["age"],
            session["answers"],
            session["diabetes"],
            session["hypertension"],
            session["asthma"]
        )

        ai_score = get_ai_risk(
            session["symptom"],
            session["age"],
            session["diabetes"],
            session["hypertension"],
            session["asthma"],
            session["answers"]
        )

        score = round(
            (rule_score + ai_score) / 2
        )
        priority = doctor_priority(
            score
        )

        severity=get_severity(score)

        confidence = calculate_confidence(
            session["symptom"],
            session["answers"]
        )


        save_result(
            data.session_id,
            session["symptom"],
            session["age"],
            session["diabetes"],
            session["hypertension"],
            session["asthma"],
            next_node,
            score,
            severity
        )

        explanation = generate_explanation(
            session["symptom"],
            severity,
            next_node,
            session["answers"]
        )
        diseases = predict_diseases(
            session["symptom"],
            session["age"],
            session["diabetes"],
            session["hypertension"],
            session["asthma"],
            session["answers"]
        )

        reasoning = generate_clinical_reasoning(
             diseases
        )

        summary = summarize_disease(
            diseases
        )

        recommended_tests = recommend_tests(
            list(diseases.keys())
        )

        tests = recommend_tests(
            list(diseases.keys())
        )

        context = build_context(
            data.session_id
        )

        history = get_patient_history(
            data.session_id
        )
        consultation = consultation_summary(
            session["symptom"],
            list(diseases.keys()),
            score,
            hiostory
        )

        journey = analyze_patient_journey(
            data.session_id
        )

        report = generate_report(
            data.session_id,
            session["age"],
            session["symptom"],
            next_node,
            score,
            severity,
            diseases,
            tests,
            consultation["reasoning"],
            history,
            consultation["priority"]
        )

        save_report(
            data.session_id,
            report
        )

        save_history(
            data.session_id,
            session["symptom"],
            next_node,
            score,
            severity
        )

        return {
            "department": next_node,
            "risk_score": score,
            "severity": severity,
            "confidence": confidence,
            "explanation": explanation,
            "possible_diseases": diseases,
            "disease_summary": summary,
            "recommended_tests": recommended_tests,
            "doctor_report": report,
        }

    update_session(
        data.session_id,
        next_node
    )
    return {
        "question": next_node["question"]
    }
@app.get("/history")
def history():
    return get_history()

@app.get("/analytics")
def analytics():
    return get_analytics()

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "India Triage Bot"
    }

@app.post("/voice-triage")
async def voice_triage(
    file: UploadFile,
    patient_id: str,
    age: int,
    diabetes: bool = False,
    hypertension: bool = False,
    asthma: bool = False
):

    temp_path = f"temp_{file.filename}"

    with open(
        temp_path,
        "wb"
    ) as f:
        f.write(
            await file.read()
        )

    text = speech_to_text(temp_path)
    pipeline_result = run_pipeline(
        patient_id,
        text,
        age,
        diabetes,
        hypertension,
        asthma
    )

    return pipeline_result

@app.post("/predict-department")
def predict(text: str):

    result = predict_department(
        text
    )

    return result

@app.post("/extract-symptoms")
def extract(
    text: str
):
    return {
        "symptoms":
        extract_symptoms(text)
    }


@app.get(
    "/patient-history/{patient_id}"
)
def patient_history(
    patient_id: str
):

    return {
        "history":
        get_patient_history(
            patient_id
        )
    }


@app.post("/consult")
def consult(
    text: str
):

    return process_consultation(
        text

    )

@app.post("/clinical-consult")
def clinical_consult(
    text: str
):

    return extract_clinical_information(
        text
    )


@app.get(
    "/doctor-dashboard/{patient_id}"
)
def dashboard(
    patient_id: str
):

    history = get_patient_history(
        patient_id
    )

    if not history:

        return {
            "error":
            "No patient history found"
        }

    latest = history[-1]

    return doctor_dashboard(
        patient_id,
        latest[2],
        latest[1],
        latest[3],
        latest[4]
    )


@app.post("/full-triage")
def full_triage(
    patient_id: str,
    text: str,
    age: int,
    diabetes: bool = False,
    hypertension: bool = False,
    asthma: bool = False
):
    result = run_pipeline(
        patient_id,
        text,
        age,
        diabetes,
        hypertension,
        asthma
    )

    conn = sqlite3.connect("triage.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO patient_history(
            patient_id,
            department,
            disease,
            risk
        )
        VALUES(?,?,?,?)
        """,
        (
            patient_id,
            result["department"]["department"],
            result["disease"]["disease"],
            result["risk"]
        )
    )

    conn.commit()
    conn.close()
    return result
