def calculate_risk(
    symptom,
    age,
    answers,
    diabetes=False,
    hypertension=False,
    asthma=False
):
    score = 0
    reasons = []

    symptom = symptom.lower()

    if symptom == "chest pain":
        score += 40
        reasons.append("Chest pain contributes +40 risk")

    elif symptom == "cough":
        score += 20
        reasons.append("Cough contributes +20 risk")

    elif symptom == "headache":
        score += 10
        reasons.append("Headache contributes +10 risk")

    for answer in answers:
        if answer.lower() == "yes":
            score += 20
            reasons.append("Positive symptom response contributes +20 risk")

    if age >= 60:
        score += 20
        reasons.append("Age above 60 contributes +20 risk")

    elif age >= 40:
        score += 10
        reasons.append("Age between 40 and 59 contributes +10 risk")

    if diabetes:
        score += 10
        reasons.append("Diabetes contributes +10 risk")

    if hypertension:
        score += 10
        reasons.append("Hypertension contributes +10 risk")

    if asthma:
        score += 10
        reasons.append("Asthma contributes +10 risk")

    score = min(score, 100)

    return score, reasons

def get_severity(score):
    if score >= 80:
        return "High"
    if score >= 50 :
        return "Medium"
    return "Low"
