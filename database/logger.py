import sqlite3
from datetime import datetime

DB_PATH = "database/detections.db"

def log_detection(label, confidence):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections (label, confidence, timestamp)
        VALUES (?, ?, ?)
    """, (label, confidence, datetime.now()))

    conn.commit()
    conn.close()


def get_logs():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT label, confidence, timestamp
        FROM detections
        ORDER BY id DESC
        LIMIT 100
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows
