import pandas as pd


class RuleEngine:

    def __init__(self):

        self.alerts = []

    def _add_alert(
        self,
        threat_type,
        severity,
        ip,
        description
    ):

        self.alerts.append({
            "threat_type": threat_type,
            "severity": severity,
            "ip": ip,
            "description": description
        })

    # -----------------------------------------
    # Brute Force Detection
    # -----------------------------------------

    def detect_brute_force(
        self,
        df,
        threshold=5
    ):

        failed = df[
            df["event"] == "login_failed"
        ]

        counts = (
            failed.groupby("ip")
            .size()
            .reset_index(
                name="failed_count"
            )
        )

        for _, row in counts.iterrows():

            if row[
                "failed_count"
            ] >= threshold:

                self._add_alert(
                    "Brute Force Attack",
                    "HIGH",
                    row["ip"],
                    (
                        f"{row['failed_count']} "
                        "failed logins."
                    )
                )

    # -----------------------------------------
    # External IP Detection
    # -----------------------------------------

    def detect_external_ip(
        self,
        df
    ):

        external = df[
            df["external_ip"] == 1
        ]

        for _, row in external.iterrows():

            self._add_alert(
                "External IP Access",
                "LOW",
                row["ip"],
                (
                    "Access from "
                    "external network."
                )
            )

    # -----------------------------------------
    # Admin Login Detection
    # -----------------------------------------

    def detect_admin_login(
        self,
        df
    ):

        admin = df[
            (
                df["user"]
                .str.lower()
                == "admin"
            )
            &
            (
                df["event"]
                == "login_success"
            )
        ]

        for _, row in admin.iterrows():

            self._add_alert(
                "Admin Login",
                "MEDIUM",
                row["ip"],
                (
                    "Admin account "
                    "logged in."
                )
            )

    # -----------------------------------------
    # API Abuse Detection
    # -----------------------------------------

    def detect_api_abuse(
        self,
        df,
        threshold=100
    ):

        counts = (
            df.groupby("ip")
            .size()
            .reset_index(
                name="requests"
            )
        )

        for _, row in counts.iterrows():

            if row[
                "requests"
            ] >= threshold:

                self._add_alert(
                    "API Abuse",
                    "HIGH",
                    row["ip"],
                    (
                        f"{row['requests']} "
                        "requests detected."
                    )
                )

    # -----------------------------------------
    # Run All Rules
    # -----------------------------------------

    def analyze(
        self,
        df
    ):

        self.alerts = []

        self.detect_brute_force(df)

        self.detect_external_ip(df)

        self.detect_admin_login(df)

        self.detect_api_abuse(df)

        return pd.DataFrame(
            self.alerts
        )