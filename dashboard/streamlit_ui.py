import streamlit as st
import plotly.express as px


class SOCDashboard:

    def render_metrics(
        self,
        logs_df,
        alerts_df
    ):

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Logs",
            len(logs_df)
        )

        c2.metric(
            "Alerts",
            len(alerts_df)
        )

        critical = len(
            alerts_df[
                alerts_df["severity"]
                == "CRITICAL"
            ]
        )

        c3.metric(
            "Critical",
            critical
        )

        c4.metric(
            "Unique IPs",
            logs_df["ip"].nunique()
        )

    def render_alerts(
        self,
        alerts_df
    ):

        st.subheader(
            "Security Alerts"
        )

        severity = st.selectbox(
            "Severity",
            ["ALL"]
            +
            list(
                alerts_df[
                    "severity"
                ].unique()
            )
        )

        filtered = alerts_df

        if severity != "ALL":

            filtered = alerts_df[
                alerts_df[
                    "severity"
                ]
                == severity
            ]

        st.dataframe(
            filtered,
            use_container_width=True
        )

        csv = (
            filtered
            .to_csv(index=False)
        )

        st.download_button(
            "Download Alerts",
            csv,
            "alerts.csv",
            "text/csv"
        )

    def render_charts(
        self,
        alerts_df
    ):

        col1, col2 = st.columns(2)

        with col1:

            severity = (
                alerts_df[
                    "severity"
                ]
                .value_counts()
                .reset_index()
            )

            severity.columns = [
                "severity",
                "count"
            ]

            fig = px.pie(
                severity,
                values="count",
                names="severity",
                title="Severity"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            threats = (
                alerts_df[
                    "threat_type"
                ]
                .value_counts()
                .reset_index()
            )

            threats.columns = [
                "threat",
                "count"
            ]

            fig = px.bar(
                threats,
                x="threat",
                y="count",
                title="Threats"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    def render_report(
        self,
        report
    ):

        st.subheader(
            "AI Security Report"
        )

        st.markdown(report)

    def render(
        self,
        logs_df,
        alerts_df,
        report=""
    ):

        st.title(
            "AI Security Assistant"
        )

        self.render_metrics(
            logs_df,
            alerts_df
        )

        st.divider()

        self.render_alerts(
            alerts_df
        )

        st.divider()

        self.render_charts(
            alerts_df
        )

        st.divider()

        if report:
            self.render_report(
                report
            )