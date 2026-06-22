def build_feature_vector(
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    answers
):
    symptoms = {
        "chest pain": 0,
        "cough": 1,
        "headache": 2
    }

    symptom_vector = [0, 0, 0]

    if symptom.lower() in symptoms:
        symptom_vector[
            symptoms[symptom.lower()]
        ] = 1

    yes_count = 0

    for answer in answers:
        if answer.lower() == "yes":
            yes_count += 1

    vector = (
        symptom_vector
        + [age]
        + [int(diabetes)]
        + [int(hypertension)]
        + [int(asthma)]
        + [yes_count]
    )

    return vector
