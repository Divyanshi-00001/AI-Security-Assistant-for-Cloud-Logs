import pandas as pd

from config import *

from ingestion.log_collector import (LogCollector)

from preprocessing.parser import (LogParser)

from detection.rule_engine import (RuleEngine)

from detection.anomaly_detector import (AnomalyDetector)

from scoring.risk_engine import (RiskEngine)

from llm.explainer import (LLMExplainer)

from agents.soc_crew import (SOCCrew)

explainer = LLMExplainer()
soc = SOCCrew()
collector = LogCollector(DB_PATH)
parser = LogParser()
rule_engine = RuleEngine()
ml_detector = (AnomalyDetector())
risk_engine = (RiskEngine())


# Load logs
logs = (collector.load_json_logs(LOG_FILE))
print("\n===== RAW LOGS =====\n")
print(logs)


# Preprocess logs
processed = (parser.preprocess(logs))
print("\n===== PROCESSED LOGS =====\n")
print(processed)

# Save logs to database
collector.save_logs(processed)


# Rule-based alerts
rule_alerts = (rule_engine.analyze(processed))
print("\n===== RULE ALERTS =====\n")
print(rule_alerts)


# ML anomalies
anomalies = (ml_detector.detect(processed))
print("\n===== ANOMALIES =====\n")
print(anomalies)

ml_alerts = (ml_detector.create_ml_alerts(anomalies))


# Combine alerts
all_alerts = pd.concat([rule_alerts, ml_alerts], ignore_index=True)


# Risk scoring
scored_alerts = (risk_engine.score_alerts(all_alerts))
print("\n===== FINAL ALERTS =====\n")
print(scored_alerts)

# Save alerts
if not scored_alerts.empty:
    collector.save_alerts(scored_alerts)
    print("\nAlerts saved to database.")


# # LLM + CrewAI 

# if not scored_alerts.empty:
#     top_alert = (scored_alerts.iloc[0].to_dict())
#     explanation = (explainer.explain_alert(top_alert))
#     print("\n===== AI ANALYSIS =====\n")
#     print(explanation)

#     report = soc.run(top_alert)
#     print("\n===== SOC REPORT =====\n")
#     print(report)


print("\n===== PIPELINE COMPLETED =====")