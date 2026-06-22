import re

def extract_clinical_entities(
    text
):

    text = text.lower()

    symptoms = []

    symptom_map = {

        "chest pain": [
            "chest pain",
            "pain in chest",
            "heaviness in chest"
        ],

        "shortness of breath": [
            "breathless",
            "breathing problem",
            "shortness of breath"
        ],

        "fever": [
            "fever",
            "high temperature"
        ],

        "cough": [
            "cough",
            "coughing"
        ]
    }

    for symptom, patterns in symptom_map.items():

        for pattern in patterns:

            if pattern in text:

                symptoms.append(
                    symptom
                )

                break

    duration = None

    match = re.search(
        r"(\d+)\s*(day|days|week|weeks|month|months)",
        text
    )

    if match:

        duration = match.group()

    return {

        "symptoms":
        symptoms,

        "duration":
        duration
    }
