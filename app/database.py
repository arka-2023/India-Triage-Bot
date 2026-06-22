import sqlite3

DB_NAME = "triage.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS triage_sessions (
        session_id TEXT PRIMARY KEY,
        symptom TEXT,
        age INTEGER,
        diabetes INTEGER,
        hypertension INTEGER,
        asthma INTEGER,
        department TEXT,
        risk_score INTEGER,
        severity TEXT
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patient_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        symptom TEXT,
        department TEXT,
        risk_score INTEGER,
        severity TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
