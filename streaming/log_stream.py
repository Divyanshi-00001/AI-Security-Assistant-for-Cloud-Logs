import time
import json

from ingestion.log_collector import LogCollector
from preprocessing.parser import LogParser
from detection.rule_engine import RuleEngine
from detection.anomaly_detector import AnomalyDetector
from scoring.risk_engine import RiskEngine
from config import DB_PATH, LOG_FILE


collector = LogCollector(DB_PATH)
parser = LogParser()
rule_engine = RuleEngine()
ml_detector = AnomalyDetector()
risk_engine = RiskEngine()


def stream_logs():

    with open(LOG_FILE, "r") as f:
        logs = json.load(f)

    for log in logs:

        print("\nNew log received:", log)

        df = parser.preprocess([log])

        rule_alerts = rule_engine.analyze(df)

        anomalies = ml_detector.detect(df)

        ml_alerts = ml_detector.create_ml_alerts(anomalies)

        all_alerts = rule_alerts

        if not ml_alerts.empty:
            all_alerts = all_alerts.append(ml_alerts)

        scored = risk_engine.score_alerts(all_alerts)

        print(scored)

        collector.save_alerts(scored)

        time.sleep(2)


if __name__ == "__main__":
    stream_logs()