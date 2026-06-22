from app.departments import DEPARTMENTS

def get_department(symptom):

    symptom = symptom.lower()

    for department, symptoms in DEPARTMENTS.items():

        for keyword in symptoms:
            if keyword in symptom:
                return department

    return "General Medicine"
