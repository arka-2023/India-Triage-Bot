import re

def extract_symptoms(
    text
):
    text = text.lower()

    symptoms = []

    symptom_map = {
        "chest pain": [
            "chest pain",
            "pain in chest"
        ],

        "fever": [
            "fever",
            "high temperature"
        ],

        "cough": [
            "cough",
            "coughing"
        ],

        "headache": [
            "headache",
            "migraine"
        ],

        "shortness of breath": [
            "breathing problem",
            "shortness of breath"
        ]
    }

    for symptom, patterns in symptom_map.items():

        for pattern in patterns:

            if re.search(
                pattern,
                text
            ):
                symptoms.append(
                    symptom
                )

                break

    return symptoms
