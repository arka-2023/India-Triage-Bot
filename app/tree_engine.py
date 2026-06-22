from app.question_tree import TRIAGE_TREE

def get_first_question(symptom):

    symptom = symptom.lower()

    if symptom in TRIAGE_TREE:
        return TRIAGE_TREE[symptom]["question"]

    return None

def get_next_node(current_node, answer):
    answer = answer.lower()
    if answer not in ["yes", "no"]:
        return None
    return current_node[answer]
