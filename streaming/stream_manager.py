import pandas as pd

from streaming.consumer import (
    LogConsumer
)

from preprocessing.parser import (
    LogParser
)

from detection.rule_engine import (
    RuleEngine
)

from detection.anomaly_detector import (
    AnomalyDetector
)

from scoring.risk_engine import (
    RiskEngine
)


class StreamManager:

    def __init__(self):

        self.consumer = (
            LogConsumer(
                "security_logs"
            )
        )

        self.parser = (
            LogParser()
        )

        self.rules = (
            RuleEngine()
        )

        self.ml = (
            AnomalyDetector()
        )

        self.risk = (
            RiskEngine()
        )

    def run(self):

        for log in (
            self.consumer.consume()
        ):

            df = pd.DataFrame(
                [log]
            )

            processed = (
                self.parser
                .preprocess(df)
            )

            rule_alerts = (
                self.rules
                .analyze(
                    processed
                )
            )

            anomalies = (
                self.ml
                .detect(
                    processed
                )
            )

            ml_alerts = (
                self.ml
                .create_ml_alerts(
                    anomalies
                )
            )

            alerts = pd.concat(
                [
                    rule_alerts,
                    ml_alerts
                ],
                ignore_index=True
            )

            scored = (
                self.risk
                .score_alerts(
                    alerts
                )
            )

            print(scored)