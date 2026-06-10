"""Small UI helper functions for the Streamlit dashboard."""

from __future__ import annotations

import os

import pandas as pd
import requests
import streamlit as st


def call_api(endpoint: str, params: dict | None = None):
    base_url = st.session_state.get(
        "api_base_url", os.getenv("API_BASE_URL", "http://localhost:8000")
    ).rstrip("/")
    endpoint = endpoint if endpoint.startswith("/") else f"/{endpoint}"

    try:
        response = requests.get(f"{base_url}{endpoint}", params=params, timeout=8)
        response.raise_for_status()
    except requests.RequestException as exc:
        st.error(f"API request failed: {exc}")
        return None

    if response.headers.get("content-type", "").startswith("text/plain"):
        return response.text
    return response.json()


def render_kpi(label: str, value) -> None:
    st.metric(label=label, value=value)


def severity_color(severity: str) -> str:
    colors = {
        "Critical": "#D62728",
        "High": "#FF7F0E",
        "Medium": "#F2C94C",
        "Low": "#2CA02C",
    }
    return colors.get(severity, "#7F7F7F")


def safe_dataframe(data) -> pd.DataFrame:
    if not data:
        return pd.DataFrame()
    return pd.DataFrame(data)
