import sqlite3

DB_NAME = "triage.db"

def get_history():

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        """
        SELECT *
        FROM triage_sessions
        ORDER BY rowid DESC
        LIMIT 50
        """
    ).fetchall()

    conn.close()

    return [
        dict(row)
        for row in rows
    ]
