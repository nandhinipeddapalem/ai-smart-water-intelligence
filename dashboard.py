import streamlit as st
import requests
import pandas as pd
from streamlit_autorefresh import st_autorefresh

st_autorefresh(interval=5000, key="datarefresh")

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Smart Water AI Dashboard", layout="wide")

st.title("🚰 Smart Water Risk Intelligence Dashboard")

# --------- Fetch Summary Data ---------
summary = requests.get(f"{API_URL}/analytics/summary").json()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", summary["total_records"])
col2.metric("Low Risk", summary["low_risk"])
col3.metric("Moderate Risk", summary["moderate_risk"])
col4.metric("High Risk", summary["high_risk"])

# --------- Zone Ranking ---------
st.subheader("🏆 Zone Risk Ranking")

zone_data = requests.get(f"{API_URL}/analytics/zone-ranking").json()

df = pd.DataFrame(zone_data)
# --------- Most Risky Zone Highlight ---------
if not df.empty:
    most_risky = df.sort_values(
        by="high_risk_percentage", ascending=False
    ).iloc[0]

    st.warning(
        f"⚠️ Most Critical Zone: {most_risky['zone_id']} "
        f"({most_risky['high_risk_percentage']}% High Risk)"
    )

st.dataframe(df, use_container_width=True)
# --------- Zone Risk Bar Chart ---------
st.subheader("📊 High Risk Percentage by Zone")

if not df.empty:
    st.bar_chart(
        data=df.set_index("zone_id")["high_risk_percentage"]
    )
# --------- Critical Alert ---------
if not df.empty and df["high_risk_percentage"].max() > 70:
    st.error("🚨 CRITICAL WATER RISK DETECTED in one or more zones!")
# --------- Risk Trend Over Time ---------
st.subheader("📈 Anomaly Score Trend")

trend_data = requests.get(f"{API_URL}/analytics/trend").json()

trend_df = pd.DataFrame(trend_data)

if not trend_df.empty:
    trend_df["timestamp"] = pd.to_datetime(trend_df["timestamp"])
    trend_df = trend_df.sort_values("timestamp")

    st.line_chart(
        trend_df.set_index("timestamp")["anomaly_score"]
    )