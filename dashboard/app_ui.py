import streamlit as st
import pandas as pd

from ingestion.log_collector import LogCollector
from llm.explainer import LLMExplainer
from config import DB_PATH

collector = LogCollector(DB_PATH)
explainer = LLMExplainer()

st.title("🛡️ AI Security SOC Dashboard")

menu = st.sidebar.selectbox(
    "Select View",
    ["Logs", "Alerts", "AI Analysis"]
)

# ----------------------
# LOGS
# ----------------------
if menu == "Logs":

    st.subheader("System Logs")

    logs = collector.fetch_logs()

    st.dataframe(logs)

# ----------------------
# ALERTS
# ----------------------
elif menu == "Alerts":

    st.subheader("Security Alerts")

    alerts = collector.fetch_alerts()

    st.dataframe(alerts)

# ----------------------
# AI ANALYSIS
# ----------------------
elif menu == "AI Analysis":

    st.subheader("Top Threat Analysis")

    alerts = collector.fetch_alerts()

    if len(alerts) > 0:

        top_alert = alerts.iloc[0].to_dict()

        st.write(top_alert)

        if st.button("Explain with AI"):

            explanation = explainer.explain_alert(top_alert)

            st.success(explanation)