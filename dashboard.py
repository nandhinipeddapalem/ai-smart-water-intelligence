import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

# Auto refresh every 5 seconds
st_autorefresh(interval=5000, key="datarefresh")

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Smart Water AI Dashboard", page_icon="🚰", layout="wide")

st.title("🚰 Smart Water Risk Intelligence Dashboard")

# --------- Top Level Summary Metrics ---------
try:
    summary = requests.get(f"{API_URL}/analytics/summary", timeout=5).json()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Records", summary.get("total_records", 0))
    col2.metric("Low Risk", summary.get("low_risk", 0))
    col3.metric("Moderate Risk", summary.get("moderate_risk", 0))
    col4.metric("High/Critical Risk", summary.get("high_risk", 0) + summary.get("critical_risk", 0))
except Exception as e:
    st.warning("⚠️ Could not fetch summary metrics. Ensure backend is running.")

st.markdown("---")

# --------- Anomaly Alert AI Detection ---------
st.subheader("🤖 AI Anomaly Alerts")
try:
    anomaly_status = requests.get(f"{API_URL}/analytics", timeout=5).json()
    if anomaly_status.get("status") == "Anomaly detected":
        st.error(f"🚨 **{anomaly_status['status']}**! Parameter **{anomaly_status['parameter']}** is out of bounds with a value of **{anomaly_status['value']}**.")
    elif anomaly_status.get("status") == "Normal":
        st.success("✅ Water Quality is Currently Normal.")
    else:
        st.info("ℹ️ " + anomaly_status.get("status", "No Data Available"))
except Exception as e:
    st.warning("⚠️ Could not fetch analytics data.")

st.markdown("---")

# --------- Charts & Visualizations ---------
st.subheader("📈 Real-time Water Parameters Trend")
try:
    water_data_resp = requests.get(f"{API_URL}/water-data", timeout=5).json()
    
    if water_data_resp:
        df = pd.DataFrame(water_data_resp)
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df = df.sort_values("timestamp")
        
        tab1, tab2, tab3, tab4 = st.tabs(["pH Level", "Temperature", "Turbidity", "Conductivity"])
        
        with tab1:
            fig_ph = px.line(df, x="timestamp", y="ph", title="pH Over Time", template="plotly_white")
            fig_ph.add_hline(y=6.5, line_dash="dash", line_color="red")
            fig_ph.add_hline(y=8.5, line_dash="dash", line_color="red")
            st.plotly_chart(fig_ph, use_container_width=True)
            
        with tab2:
            fig_temp = px.line(df, x="timestamp", y="temperature", title="Temperature (°C) Over Time", template="plotly_white")
            fig_temp.add_hline(y=10.0, line_dash="dash", line_color="red")
            fig_temp.add_hline(y=35.0, line_dash="dash", line_color="red")
            st.plotly_chart(fig_temp, use_container_width=True)
            
        with tab3:
            fig_turb = px.line(df, x="timestamp", y="turbidity", title="Turbidity (NTU) Over Time", template="plotly_white")
            fig_turb.add_hline(y=5.0, line_dash="dash", line_color="red")
            st.plotly_chart(fig_turb, use_container_width=True)
            
        with tab4:
            fig_cond = px.line(df, x="timestamp", y="conductivity", title="Conductivity (µS/cm) Over Time", template="plotly_white")
            fig_cond.add_hline(y=800.0, line_dash="dash", line_color="red")
            st.plotly_chart(fig_cond, use_container_width=True)
            
        st.markdown("---")
        st.subheader("📋 Latest Readings Table")
        st.dataframe(df.tail(10).sort_values("timestamp", ascending=False), use_container_width=True)
    else:
        st.info("📭 No water data available yet.")
        
except Exception as e:
    st.warning("⚠️ Could not fetch real-time chart data.")

st.markdown("---")

# --------- Zone Ranking ---------
st.subheader("🏆 Zone Risk Ranking")
try:
    zone_data = requests.get(f"{API_URL}/analytics/zone-ranking", timeout=5).json()
    zone_df = pd.DataFrame(zone_data)
    
    if not zone_df.empty:
        most_risky = zone_df.sort_values(by="high_risk_percentage", ascending=False).iloc[0]
        if most_risky['high_risk_percentage'] > 0:
            st.warning(f"⚠️ Most Critical Zone: {most_risky['zone_id']} ({most_risky['high_risk_percentage']}% High Risk)")
        
        fig_zone = px.bar(zone_df, x="zone_id", y="high_risk_percentage", title="High Risk Percentage by Zone", template="plotly_white")
        st.plotly_chart(fig_zone, use_container_width=True)
    else:
        st.info("📭 No zone risk data available yet.")
        
except Exception as e:
    st.warning("⚠️ Could not fetch zone ranking data.")