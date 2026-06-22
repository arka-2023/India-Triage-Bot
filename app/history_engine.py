import sqlite3

DB_FILE = "triage.db"

def save_history(
    patient_id,
    symptom,
    department,
    risk_score,
    severity
):
    conn = sqlite3.connect(DB_FILE)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO patient_history
        (
            patient_id,
            symptom,
            department,
            risk_score,
            severity
        )
        VALUES (?,?,?,?,?)
        """,
        (
            patient_id,
            symptom,
            department,
            risk_score,
            severity
        )
    )

    conn.commit()
    conn.close()
