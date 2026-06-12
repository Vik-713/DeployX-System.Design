import sqlite3

DB_PATH = "deployx.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            name            TEXT    UNIQUE NOT NULL,
            current_version TEXT    NOT NULL DEFAULT 'v1.0',
            created_at      TEXT    NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS deployments (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            app_name     TEXT NOT NULL,
            version      TEXT NOT NULL,
            status       TEXT NOT NULL,
            stage_failed TEXT,
            timestamp    TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS configs (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            app_name TEXT NOT NULL,
            key      TEXT NOT NULL,
            value    TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            app_name  TEXT NOT NULL,
            message   TEXT NOT NULL,
            level     TEXT NOT NULL DEFAULT 'INFO',
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("[DB] Database initialized successfully.")