DISEASE_MAP = {
    "chest pain": {
        "Angina": 50,
        "Myocardial Infarction": 60,
        "GERD": 20
    },

    "cough": {
        "Common Cold": 40,
        "Bronchitis": 50,
        "Pneumonia": 60
    },

    "headache": {
        "Migraine": 60,
        "Tension Headache": 50,
        "Hypertension": 40
    },

    "fever": {
        "Viral Infection": 60,
        "Typhoid": 40,
        "Malaria": 45
    },

    "shortness of breath": {
        "Asthma": 60,
        "COPD": 50,
        "Pneumonia": 55
    },

    "abdominal pain": {
        "Gastritis": 50,
        "Appendicitis": 60,
        "Food Poisoning": 40
    }
}

def predict_diseases(
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    answers
):
    symptom = symptom.lower()

    diseases = DISEASE_MAP.get(
        symptom,
        {}
    ).copy()

    if symptom == "chest pain":

        if age >= 60:
            diseases["Myocardial Infarction"] += 15

        if hypertension:
            diseases["Angina"] += 10

        if diabetes:
            diseases["Myocardial Infarction"] += 10

    elif symptom == "cough":

        if asthma:
            diseases["Bronchitis"] += 10

        if age >= 60:
            diseases["Pneumonia"] += 15

    elif symptom == "headache":

        if hypertension:
            diseases["Hypertension"] += 20

    yes_count = 0

    for answer in answers:
        if answer.lower() == "yes":
            yes_count += 1

    for disease in diseases:
        diseases[disease] += yes_count * 5

    diseases = dict(
        sorted(
            diseases.items(),
            key=lambda x: x[1],
            reverse=True
        )
    )

    return diseases
