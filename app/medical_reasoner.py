from app.medical_knowledge import DISEASE_INFO

def reason(
    diseases
):

    if not diseases:
        return {}

    top_disease = max(
        diseases,
        key=diseases.get
    )

    info = DISEASE_INFO.get(
        top_disease,
        {}
    )

    return {

        "most_likely_disease":
        top_disease,

        "department":
        info.get(
            "department"
        ),

        "severity":
        info.get(
            "severity"
        ),

        "tests":
        info.get(
            "tests",
            []
        )
    }
