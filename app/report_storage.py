import sqlite3

DB_FILE = "triage.db"

def save_report(
    patient_id,
    report
):
    conn = sqlite3.connect(
        DB_FILE
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS doctor_reports(
            id INTEGER PRIMARY KEY,
            patient_id TEXT,
            report TEXT
        )
        """
    )

    cursor.execute(
        """
        INSERT INTO doctor_reports(
            patient_id,
            report
        )
        VALUES(?,?)
        """,
        (
            patient_id,
            str(report)
        )
    )

    conn.commit()
    conn.close()
def get_reports(
    patient_id
):

    conn = sqlite3.connect(
        DB_FILE
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT report
        FROM doctor_reports
        WHERE patient_id=?
        """,
        (
            patient_id,
        )
    )

    rows = cursor.fetchall()

    conn.close()

    return rows
