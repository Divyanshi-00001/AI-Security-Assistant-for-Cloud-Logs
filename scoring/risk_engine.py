class RiskEngine:

    def __init__(self):

        self.weights = {

            "Brute Force Attack":
                90,

            "API Abuse":
                80,

            "Anomalous Activity":
                70,

            "Admin Login":
                50,

            "External IP Access":
                30
        }

    def calculate_score(
        self,
        alert
    ):

        score = self.weights.get(
            alert[
                "threat_type"
            ],
            20
        )

        ip = str(
            alert["ip"]
        )

        if not ip.startswith(
            (
                "192.168",
                "10.",
                "172."
            )
        ):

            score += 10

        score = min(
            score,
            100
        )

        return score

    def get_severity(
        self,
        score
    ):

        if score >= 85:
            return "CRITICAL"

        elif score >= 70:
            return "HIGH"

        elif score >= 40:
            return "MEDIUM"

        return "LOW"

    def get_priority(
        self,
        severity
    ):

        mapping = {

            "CRITICAL": "P1",

            "HIGH": "P2",

            "MEDIUM": "P3",

            "LOW": "P4"
        }

        return mapping[
            severity
        ]

    def score_alerts(
        self,
        alerts_df
    ):

        if alerts_df.empty:

            return alerts_df

        alerts = (
            alerts_df.copy()
        )

        alerts[
            "risk_score"
        ] = alerts.apply(
            self.calculate_score,
            axis=1
        )

        alerts[
            "severity"
        ] = alerts[
            "risk_score"
        ].apply(
            self.get_severity
        )

        alerts[
            "priority"
        ] = alerts[
            "severity"
        ].apply(
            self.get_priority
        )

        alerts = alerts.sort_values(
            by="risk_score",
            ascending=False
        )

        return alerts