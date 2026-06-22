from pydantic import BaseModel

class SymptomRequest(BaseModel):
    symptom: str
    age: int

    diabetes: bool = False
    hypertension: bool = False
    asthma: bool = False

class TriageResponse(BaseModel):
    symptom: str
    department: str

class QuestionResponse(BaseModel):
    symptom: str
    question: str

class StartTriageResponse(BaseModel):
    session_id: str
    question: str

class AnswerRequest(BaseModel):
    session_id: str
    answer: str

class AnswerResponse(BaseModel):
    question: str | None = None
    department: str | None = None
    risk_score: int | None = None
    severity: str | None = None
    confidence: int | None = None
    explanation: list[str] | None = None
    possible_diseases: dict[str, int] | None = None
    disease_summary: dict | None = None
    recommended_tests: list[str] | None = None
