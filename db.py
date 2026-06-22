import mysql.connector

DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "yourpassword",
    "database": "deployx"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id              INT AUTO_INCREMENT PRIMARY KEY,
            name            VARCHAR(255) UNIQUE NOT NULL,
            current_version VARCHAR(50)  NOT NULL DEFAULT 'v1.0',
            created_at      VARCHAR(50)  NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS deployments (
            id           INT AUTO_INCREMENT PRIMARY KEY,
            app_name     VARCHAR(255) NOT NULL,
            version      VARCHAR(50)  NOT NULL,
            status       VARCHAR(50)  NOT NULL,
            stage_failed VARCHAR(50),
            timestamp    VARCHAR(50)  NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS configs (
            id       INT AUTO_INCREMENT PRIMARY KEY,
            app_name VARCHAR(255) NOT NULL,
            key_name VARCHAR(255) NOT NULL,
            value    VARCHAR(255) NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id        INT AUTO_INCREMENT PRIMARY KEY,
            app_name  VARCHAR(255) NOT NULL,
            message   TEXT         NOT NULL,
            level     VARCHAR(20)  NOT NULL DEFAULT 'INFO',
            timestamp VARCHAR(50)  NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("[DB] MySQL database initialized successfully.")