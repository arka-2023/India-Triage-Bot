import sqlite3

DB_NAME = "triage.db"

def save_result(
    session_id,
    symptom,
    age,
    diabetes,
    hypertension,
    asthma,
    department,
    risk_score,
    severity
):
    conn = sqlite3.connect(DB_NAME)

    conn.execute(
        """
        INSERT OR REPLACE INTO triage_sessions
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            session_id,
            symptom,
            age,
            diabetes,
            hypertension,
            asthma,
            department,
            risk_score,
            severity
        )
    )

    conn.commit()
    conn.close()
