from datetime import datetime
from db import get_connection


class Application:

    def __init__(self, name, current_version="v1.0"):
        self.name = name
        self.current_version = current_version
        self.created_at = str(datetime.now())

    def insert(self):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO applications (name, current_version, created_at) VALUES (%s, %s, %s)",
                (self.name, self.current_version, self.created_at)
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"[Error] {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def get(name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name, current_version FROM applications WHERE name = %s",
            (name,)
        )
        row = cursor.fetchone()
        conn.close()
        if row:
            return {"name": row[0], "current_version": row[1]}
        return None

    @staticmethod
    def update_version(name, version):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE applications SET current_version = %s WHERE name = %s",
            (version, name)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def fetch_all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, current_version, created_at FROM applications")
        rows = cursor.fetchall()
        conn.close()
        return rows


class Deployment:

    def __init__(self, app_name, version, status, stage_failed=None):
        self.app_name = app_name
        self.version = version
        self.status = status
        self.stage_failed = stage_failed
        self.timestamp = str(datetime.now())

    def insert(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO deployments (app_name, version, status, stage_failed, timestamp)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (self.app_name, self.version, self.status, self.stage_failed, self.timestamp)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def fetch_all(app_name=None):
        conn = get_connection()
        cursor = conn.cursor()
        if app_name:
            cursor.execute(
                "SELECT app_name, version, status, stage_failed, timestamp FROM deployments WHERE app_name = %s",
                (app_name,)
            )
        else:
            cursor.execute(
                "SELECT app_name, version, status, stage_failed, timestamp FROM deployments"
            )
        rows = cursor.fetchall()
        conn.close()
        return rows


class Log:

    def __init__(self, app_name, message, level="INFO"):
        self.app_name = app_name
        self.message = message
        self.level = level
        self.timestamp = str(datetime.now())

    def insert(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO logs (app_name, message, level, timestamp) VALUES (%s, %s, %s, %s)",
            (self.app_name, self.message, self.level, self.timestamp)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def fetch_all(app_name=None):
        conn = get_connection()
        cursor = conn.cursor()
        if app_name:
            cursor.execute(
                "SELECT app_name, message, level, timestamp FROM logs WHERE app_name = %s",
                (app_name,)
            )
        else:
            cursor.execute("SELECT app_name, message, level, timestamp FROM logs")
        rows = cursor.fetchall()
        conn.close()
        return rows


class Config:

    @staticmethod
    def set(app_name, key, value):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO configs (app_name, key_name, value) VALUES (%s, %s, %s)",
            (app_name, key, value)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def get_all(app_name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT key_name, value FROM configs WHERE app_name = %s",
            (app_name,)
        )
        rows = cursor.fetchall()
        conn.close()
        return rows