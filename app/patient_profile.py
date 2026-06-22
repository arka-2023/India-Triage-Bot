import sqlite3

def build_patient_profile(
    patient_id
):
    history = get_patient_history(patient_id)
    return {
        "patient_id": patient_id,
        "history": history
    }

DB_FILE = "triage.db"

def get_patient_history(
    patient_id
):

    conn = sqlite3.connect(
        DB_FILE
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patient_history(
        id INTEGER PRIMARY KEY,
        patient_id TEXT,
        department TEXT,
        disease TEXT,
        risk INTEGER
    )
    """)

    cursor.execute(
        """
        SELECT *
        FROM patient_history
        WHERE patient_id=?
        """,
        (patient_id,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows
