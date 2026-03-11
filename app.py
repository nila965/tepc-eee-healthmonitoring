import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

# -------------------------------
# THINGSPEAK SETTINGS
# -------------------------------
CHANNEL_ID = "3254742"
READ_API_KEY = "1W3VRELD11ICYPKH"

url = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json?api_key={READ_API_KEY}&results=50"

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="IoT Health Monitoring Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Health Monitoring Dashboard")
st.markdown("Real-time IoT Sensor Monitoring System")

# -------------------------------
# AUTO REFRESH EVERY 15 SECONDS
# -------------------------------
st_autorefresh(interval=15000, key="refresh")

# -------------------------------
# FETCH DATA FROM THINGSPEAK
# -------------------------------
response = requests.get(url)
data = response.json()

feeds = data["feeds"]

df = pd.DataFrame(feeds)

# Rename columns
df = df.rename(columns={
    "field1": "Temperature",
    "field2": "Humidity",
    "field3": "Sound",
    "field4": "BPM",
    "field5": "SpO2",
    "field6": "PulseRaw"
})

# Convert numeric
df["Temperature"] = pd.to_numeric(df["Temperature"])
df["Humidity"] = pd.to_numeric(df["Humidity"])
df["Sound"] = pd.to_numeric(df["Sound"])
df["BPM"] = pd.to_numeric(df["BPM"])
df["SpO2"] = pd.to_numeric(df["SpO2"])
df["PulseRaw"] = pd.to_numeric(df["PulseRaw"])

# Time column
df["created_at"] = pd.to_datetime(df["created_at"])

latest = df.iloc[-1]

# -------------------------------
# KPI CARDS
# -------------------------------
col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric("🌡 Temperature", f"{latest['Temperature']} °C")
col2.metric("💧 Humidity", f"{latest['Humidity']} %")
col3.metric("🔊 Sound", f"{latest['Sound']}")
col4.metric("❤️ BPM", f"{latest['BPM']}")
col5.metric("🫁 SpO2", f"{latest['SpO2']} %")
col6.metric("📈 Raw Pulse", f"{latest['PulseRaw']}")

st.markdown("---")

# -------------------------------
# CHARTS
# -------------------------------

colA, colB = st.columns(2)

with colA:

    fig_temp = px.line(
        df,
        x="created_at",
        y="Temperature",
        title="Temperature Trend",
        markers=True
    )

    st.plotly_chart(fig_temp, use_container_width=True)

with colB:

    fig_hum = px.line(
        df,
        x="created_at",
        y="Humidity",
        title="Humidity Trend",
        markers=True
    )

    st.plotly_chart(fig_hum, use_container_width=True)

colC, colD = st.columns(2)

with colC:

    fig_bpm = px.line(
        df,
        x="created_at",
        y="BPM",
        title="Heart Rate (BPM)",
        markers=True,
        color_discrete_sequence=["red"]
    )

    st.plotly_chart(fig_bpm, use_container_width=True)

with colD:

    fig_spo2 = px.line(
        df,
        x="created_at",
        y="SpO2",
        title="SpO2 Monitoring",
        markers=True,
        color_discrete_sequence=["green"]
    )

    st.plotly_chart(fig_spo2, use_container_width=True)

# -------------------------------
# SOUND STATUS
# -------------------------------

st.subheader("🔊 Sound Detection")

fig_sound = px.bar(
    df,
    x="created_at",
    y="Sound",
    title="Sound Detection Timeline"
)

st.plotly_chart(fig_sound, use_container_width=True)

# -------------------------------
# RAW PULSE GRAPH
# -------------------------------

st.subheader("📈 Raw Pulse Sensor Signal")

fig_raw = px.line(
    df,
    x="created_at",
    y="PulseRaw",
    title="Raw Pulse Sensor Data"
)

st.plotly_chart(fig_raw, use_container_width=True)

# -------------------------------
# DATA TABLE
# -------------------------------

st.subheader("📋 Sensor Data Table")
st.dataframe(df.tail(20))