import sqlite3

DB_NAME = "triage.db"

def get_analytics():

    conn = sqlite3.connect(DB_NAME)

    total = conn.execute(
        """
        SELECT COUNT(*)
        FROM triage_sessions
        """
    ).fetchone()[0]

    emergency = conn.execute(
        """
        SELECT COUNT(*)
        FROM triage_sessions
        WHERE department='Emergency'
        """
    ).fetchone()[0]

    critical = conn.execute(
        """
        SELECT COUNT(*)
        FROM triage_sessions
        WHERE severity='Critical'
        """
    ).fetchone()[0]

    conn.close()

    return {
        "total_cases": total,
        "emergency_cases": emergency,
        "critical_cases": critical
    }
