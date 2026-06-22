def analyze_history(history):

    if len(history) == 0:
        return "No previous medical history available."

    visits = len(history)

    departments = []

    for row in history:
        departments.append(row[3])

    most_common = max(
        set(departments),
        key=departments.count
    )

    return (
        f"{visits} previous consultations found. "
        f"Most frequent department: {most_common}."
    )
