def check_emergency(symptom, answers):
    symptom = symptom.lower()
    if symptom == "chest pain":
        if len(answers) >= 2:
            if answers[0].lower() == "yes" and answers[1].lower() == "yes":
                return True
    if symptom == "shortness of breath":
        if len(answers) >= 2:
            if answers[0] == "yes" and answers[1] == "yes":
                return True
    if symptom == "abdominal pain":
        if len(answers) >= 2:
            if answers[0] == "yes" and answers[1] == "yes":
                return True
    return False
