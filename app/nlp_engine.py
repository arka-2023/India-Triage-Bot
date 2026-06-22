import re

def extract_clinical_information(
    text
):

    text = text.lower()

    result = {

        "symptoms": [],
        "duration": None,
        "severity": None,
        "comorbidities": []
    }

    symptom_map = {

        "chest pain":
        "chest pain",

        "fever":
        "fever",

        "cough":
        "cough",

        "headache":
        "headache",

        "breathing problem":
        "shortness of breath"
    }

    for key in symptom_map:

        if key in text:

            result["symptoms"].append(
                symptom_map[key]
            )

    duration_patterns = [

        r"(\d+)\s*days",

        r"(\d+)\s*weeks",

        r"(\d+)\s*months"
    ]

    for pattern in duration_patterns:

        match = re.search(
            pattern,
            text
        )

        if match:

            result["duration"] = \
            match.group()

    if "severe" in text:

        result["severity"] = "high"

    elif "mild" in text:

        result["severity"] = "low"

    if "diabetes" in text:

        result["comorbidities"].append(
            "diabetes"
        )

    if "hypertension" in text:

        result["comorbidities"].append(
            "hypertension"
        )

    if "asthma" in text:

        result["comorbidities"].append(
            "asthma"
        )

    return result
