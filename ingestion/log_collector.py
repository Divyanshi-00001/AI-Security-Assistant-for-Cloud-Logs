import json
import sqlite3
import pandas as pd
from pathlib import Path


class LogCollector:

    def __init__(self, db_path):
        self.db_path = db_path
        self.initialize_database()

    def initialize_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # Logs Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            user TEXT,
            ip TEXT,
            event TEXT,
            service TEXT
        )
        """)
        # Alerts Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            threat_type TEXT,
            severity TEXT,
            risk_score INTEGER,
            priority TEXT,
            ip TEXT,
            description TEXT,
            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP
        )
        """)

        conn.commit()
        conn.close()

    def load_json_logs(
        self,
        file_path
    ):

        file_path = Path(file_path)

        if not file_path.exists():

            raise FileNotFoundError(
                f"{file_path} not found."
            )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            logs = json.load(file)

        return pd.DataFrame(logs)

    def save_logs(
        self,
        df
    ):

        conn = sqlite3.connect(
            self.db_path
        )

        columns = [
            "timestamp",
            "user",
            "ip",
            "event",
            "service"
        ]

        df[columns].to_sql(
            "logs",
            conn,
            if_exists="append",
            index=False
        )

        conn.close()

    def save_alerts(
        self,
        alerts_df
    ):

        conn = sqlite3.connect(
            self.db_path
        )

        columns = [
            "threat_type",
            "severity",
            "risk_score",
            "priority",
            "ip",
            "description"
        ]

        alerts_df[
            columns
        ].to_sql(
            "alerts",
            conn,
            if_exists="append",
            index=False
        )

        conn.close()

    def fetch_logs(self):

        conn = sqlite3.connect(
            self.db_path
        )

        df = pd.read_sql_query(
            "SELECT * FROM logs",
            conn
        )

        conn.close()

        return df

    def fetch_alerts(self):

        conn = sqlite3.connect(
            self.db_path
        )

        df = pd.read_sql_query(
            "SELECT * FROM alerts",
            conn
        )

        conn.close()

        return df