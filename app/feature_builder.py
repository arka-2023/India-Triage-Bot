def build_features(
    age,
    diabetes,
    hypertension,
    asthma,
    symptoms
):

    return {

        "age": age,

        "diabetes":
        int(diabetes),

        "hypertension":
        int(hypertension),

        "asthma":
        int(asthma),

        "symptom_count":
        len(symptoms)
    }
