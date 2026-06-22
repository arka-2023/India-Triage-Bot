from app.patient_profile import (
    get_patient_history
)

def build_context(
    patient_id
):

    history = get_patient_history(
        patient_id
    )

    visits = len(history)

    return {

        "previous_visits":
        visits,

        "history":
        history
    }
