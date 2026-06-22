DISEASE_INFO = {
    "Myocardial Infarction":
        "A heart attack caused by reduced blood flow to the heart.",

    "Angina":
        "Chest pain caused by reduced oxygen supply to the heart.",

    "GERD":
        "Acid reflux disease causing burning chest discomfort.",

    "Pneumonia":
        "Lung infection causing cough and breathing difficulty.",

    "Bronchitis":
        "Inflammation of airways causing cough and mucus.",

    "Migraine":
        "Neurological headache disorder."
}


def summarize_disease(predictions):

    if not predictions:
        return None

    top_disease = max(
        predictions,
        key=predictions.get
    )

    return {
        "top_disease": top_disease,
        "description":
            DISEASE_INFO.get(
                top_disease,
                "No description available."
            )
    }
