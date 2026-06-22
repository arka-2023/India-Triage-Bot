TESTS = {

    "Myocardial Infarction": [
        "ECG",
        "Troponin Test",
        "Echocardiogram"
    ],

    "Angina": [
        "Stress Test",
        "ECG"
    ],

    "GERD": [
        "Endoscopy"
    ],

    "Migraine": [
        "Neurological Examination"
    ]
}

def recommend_tests(diseases):

    tests = []

    for disease in diseases:

        if disease in TESTS:
            tests.extend(
                TESTS[disease]
            )

    return list(set(tests))
