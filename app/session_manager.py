import uuid

SESSIONS = {}

def create_session(
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    tree
):

    session_id = str(uuid.uuid4())

    SESSIONS[session_id] = {
        "symptom": symptom,
        "age": age,

        "diabetes": diabetes,
        "hypertension": hypertension,
        "asthma": asthma,

        "current_node": tree,
        "answers": []
    }
    return session_id

def get_session(session_id):
    return SESSIONS.get(session_id)

def update_session(session_id, node):

    if session_id in SESSIONS:
        SESSIONS[session_id]["current_node"] = node
