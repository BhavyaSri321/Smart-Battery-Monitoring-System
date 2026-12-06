import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Smart Battery Monitoring System",
    page_icon="🔋",
    layout="wide"
)

# Main title
st.title("🔋 Smart Battery Monitoring System")
st.write("Monitor battery performance using simulated readings.")

st.sidebar.header("Battery Controls")

# Input values
battery = st.sidebar.slider("Battery Percentage (%)", 0, 100, 75)
voltage = st.sidebar.slider("Voltage (V)", 0.0, 15.0, 12.0, 0.1)
current = st.sidebar.slider("Current (A)", 0.0, 10.0, 2.5, 0.1)
temperature = st.sidebar.slider("Temperature (°C)", 0, 100, 30)

status = st.sidebar.selectbox(
    "Battery Status",
    ["Charging", "Discharging", "Idle"]
)

# Battery overview
st.subheader("Battery Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Battery Level", f"{battery}%")
col2.metric("Voltage", f"{voltage} V")
col3.metric("Current", f"{current} A")
col4.metric("Temperature", f"{temperature} °C")

# Battery status
st.subheader("Battery Status")
st.info(f"Current Status: {status}")

# Warning messages
if battery < 20:
    st.warning("⚠️ Low Battery Warning!")

if temperature > 45:
    st.warning("⚠️ High Temperature Warning!")

if battery >= 20 and temperature <= 45:
    st.success("Battery readings are within the demo limits.")

# Battery history graph
st.subheader("Battery Level History")

history = pd.DataFrame({
    "Time": ["1", "2", "3", "4", "5"],
    "Battery Percentage": [
        max(0, battery - 20),
        max(0, battery - 15),
        max(0, battery - 10),
        max(0, battery - 5),
        battery
    ]
})

st.line_chart(history.set_index("Time"))

# Footer
st.caption(
    "Note: All readings are simulated for this software prototype. "
    "No physical battery or sensor is connected."
)
