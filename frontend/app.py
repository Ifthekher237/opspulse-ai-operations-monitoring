"""Streamlit dashboard for OpsPulse."""

from __future__ import annotations

import os

import pandas as pd
import plotly.express as px
import streamlit as st

from ui_helpers import call_api, render_kpi, safe_dataframe, severity_color


st.set_page_config(
    page_title="OpsPulse",
    page_icon="OP",
    layout="wide",
)

st.title("OpsPulse — AI Operations Monitoring Platform")
st.write(
    "OpsPulse simulates operational telemetry, detects anomalies, scores incidents, "
    "and summarizes system health."
)

with st.sidebar:
    st.header("Controls")
    api_base_url = st.text_input(
        "API base URL",
        value=os.getenv("API_BASE_URL", "http://localhost:8000"),
    )
    st.session_state["api_base_url"] = api_base_url
    record_count = st.slider("Number of records", min_value=50, max_value=500, value=200)
    anomaly_rate = st.slider(
        "Anomaly rate",
        min_value=0.01,
        max_value=0.25,
        value=0.08,
        step=0.01,
    )
    generate_clicked = st.button("Generate & Analyze", use_container_width=True)
    refresh_clicked = st.button("Refresh Dashboard", use_container_width=True)


def load_dashboard_data() -> dict:
    summary = call_api("/dashboard-summary") or {}
    telemetry = call_api("/telemetry", params={"limit": record_count}) or {}
    incidents = call_api("/incidents", params={"limit": 100}) or {}
    metrics_text = call_api("/metrics") or ""
    return {
        "summary": summary,
        "telemetry": telemetry.get("records", []),
        "incidents": incidents.get("incidents", []),
        "analysis": st.session_state.get("analysis", {}),
        "metrics_text": metrics_text,
    }


if generate_clicked:
    call_api("/generate", params={"n": record_count, "anomaly_rate": anomaly_rate})
    st.session_state["analysis"] = call_api("/analyze") or {}

if refresh_clicked or "dashboard_data" not in st.session_state or generate_clicked:
    st.session_state["dashboard_data"] = load_dashboard_data()

dashboard_data = st.session_state.get("dashboard_data", load_dashboard_data())
summary = dashboard_data.get("summary", {})
telemetry_records = dashboard_data.get("telemetry", [])
incident_records = dashboard_data.get("incidents", [])
analysis = dashboard_data.get("analysis", {})
metrics_text = dashboard_data.get("metrics_text", "")

severity_counts = summary.get("severity_counts", {})
total_records = summary.get("total_records", len(telemetry_records))
total_incidents = summary.get("total_incidents", len(incident_records))
critical_incidents = summary.get("critical_incidents", severity_counts.get("Critical", 0))
high_incidents = summary.get("high_incidents", severity_counts.get("High", 0))

kpi_cols = st.columns(6)
with kpi_cols[0]:
    render_kpi("Total Records", total_records)
with kpi_cols[1]:
    render_kpi("Total Incidents", total_incidents)
with kpi_cols[2]:
    render_kpi("Critical Incidents", critical_incidents)
with kpi_cols[3]:
    render_kpi("High Incidents", high_incidents)
with kpi_cols[4]:
    render_kpi("Average Latency", f"{summary.get('avg_latency', 0)} ms")
with kpi_cols[5]:
    render_kpi("Average Error Rate", summary.get("avg_error_rate", 0))

left_col, right_col = st.columns([1, 2])

with left_col:
    st.subheader("Severity Distribution")
    if severity_counts:
        severity_df = pd.DataFrame(
            [{"severity": severity, "count": count} for severity, count in severity_counts.items()]
        )
        severity_df["color"] = severity_df["severity"].map(severity_color)
        fig = px.bar(
            severity_df,
            x="severity",
            y="count",
            color="severity",
            color_discrete_map={
                severity: severity_color(severity) for severity in severity_df["severity"]
            },
        )
        fig.update_layout(showlegend=False, margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No incidents available yet.")

with right_col:
    st.subheader("Telemetry Trends")
    telemetry_df = safe_dataframe(telemetry_records)
    if not telemetry_df.empty:
        telemetry_df = telemetry_df.reset_index().rename(columns={"index": "record_index"})
        trend_df = telemetry_df.melt(
            id_vars=["record_index"],
            value_vars=["latency_ms", "cpu_usage", "memory_usage"],
            var_name="metric",
            value_name="value",
        )
        fig = px.line(trend_df, x="record_index", y="value", color="metric")
        fig.update_layout(margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Generate telemetry to show trends.")

st.subheader("Incident Table")
incident_df = safe_dataframe(incident_records)
if not incident_df.empty:
    display_columns = [
        "timestamp",
        "service_name",
        "severity",
        "likely_cause",
        "recommended_action",
        "cpu_usage",
        "memory_usage",
        "latency_ms",
        "error_rate",
    ]
    st.dataframe(incident_df[display_columns], use_container_width=True, hide_index=True)
else:
    st.info("No incidents detected in the current dataset.")

st.subheader("Incident Summary")
st.success(
    analysis.get(
        "summary",
        "Run Generate & Analyze to create a fresh incident summary.",
    )
)

st.subheader("Prometheus-style Metrics")
st.code(metrics_text or "Metrics are not available yet.", language="text")

st.subheader("Operational AI Explanation")
st.markdown(
    """
- Telemetry is generated from realistic service metrics such as CPU, memory, latency, errors, throughput, temperature, and network latency.
- IsolationForest detects unusual combinations of metric values without needing labelled incident data.
- A simple rule-based severity layer turns anomalous records into Low, Medium, High, or Critical incidents.
- Redis stores the latest telemetry and incident data when available, while memory fallback keeps the app usable locally.
- This matters because deployed AI and software systems need monitoring, fast incident visibility, and clear operational signals.
"""
)
