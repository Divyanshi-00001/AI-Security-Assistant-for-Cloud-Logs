import pandas as pd

from sklearn.ensemble import (
    IsolationForest
)

from sklearn.preprocessing import (
    LabelEncoder
)


class AnomalyDetector:

    def __init__(self):

        self.model = (
            IsolationForest(
                contamination=0.1,
                random_state=42
            )
        )

        self.encoder = (
            LabelEncoder()
        )

    def prepare_features(
        self,
        df
    ):

        data = df.copy()

        data[
            "service_encoded"
        ] = self.encoder.fit_transform(
            data["service"]
        )

        features = data[
            [
                "hour",
                "failed_flag",
                "external_ip",
                "service_encoded"
            ]
        ]

        return features

    def detect(
        self,
        df
    ):

        if len(df) < 5:

            return pd.DataFrame()

        X = self.prepare_features(
            df
        )

        predictions = (
            self.model.fit_predict(
                X
            )
        )

        data = df.copy()

        data[
            "anomaly"
        ] = predictions

        anomalies = data[
            data["anomaly"]
            == -1
        ]

        return anomalies

    def create_ml_alerts(
        self,
        anomalies
    ):

        alerts = []

        for _, row in (
            anomalies.iterrows()
        ):

            alerts.append({

                "threat_type":
                    "Anomalous Activity",

                "severity":
                    "MEDIUM",

                "ip":
                    row["ip"],

                "description":
                    (
                        "ML model detected "
                        "unusual behavior."
                    )
            })

        return pd.DataFrame(
            alerts
        )