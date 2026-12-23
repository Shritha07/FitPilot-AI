import sqlite3
from config import DB_PATH

def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS workouts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workout_date TEXT NOT NULL,
                workout_name TEXT NOT NULL,
                duration_minutes INTEGER NOT NULL CHECK(duration_minutes > 0),
                notes TEXT DEFAULT ''
            )
        """)
        conn.commit()

def add_workout(workout_date, workout_name, duration_minutes, notes=""):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO workouts (workout_date, workout_name, duration_minutes, notes) VALUES (?, ?, ?, ?)",
            (workout_date, workout_name, duration_minutes, notes),
        )
        conn.commit()

def get_workouts():
    with get_connection() as conn:
        cursor = conn.execute(
            "SELECT workout_date, workout_name, duration_minutes, notes FROM workouts ORDER BY workout_date DESC, id DESC"
        )
        return cursor.fetchall()
