TESTS = {
    "Myocardial Infarction": [
        "ECG",
        "Troponin Test",
        "Echocardiogram"
    ],

    "Angina": [
        "ECG",
        "Stress Test",
        "Echocardiogram"
    ],

    "GERD": [
        "Upper GI Endoscopy",
        "pH Monitoring"
    ],

    "Pneumonia": [
        "Chest X-Ray",
        "CBC",
        "Sputum Culture"
    ],

    "Bronchitis": [
        "Chest X-Ray",
        "Pulmonary Function Test"
    ],

    "Migraine": [
        "Neurological Examination",
        "MRI Brain"
    ]
}


def recommend_tests(diseases):

    if not diseases:
        return []

    top_disease = max(
        diseases,
        key=diseases.get
    )

    return TESTS.get(
        top_disease,
        ["General Physician Consultation"]
    )
