
import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Smart Battery Monitoring System",
    page_icon="🔋",
    layout="wide"
)

# Initialize session data
if "battery" not in st.session_state:
    st.session_state.battery = 85

if "history" not in st.session_state:
    st.session_state.history = []

if "running" not in st.session_state:
    st.session_state.running = False

# Custom design
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

# Heading
st.title("🔋 Smart Battery Monitoring System")
st.write("Real-time battery performance monitoring dashboard")
st.caption("Prototype using simulated battery readings")

st.divider()

# Sidebar
st.sidebar.header("System Controls")

if st.sidebar.button("Start Monitoring"):
    st.session_state.running = True

if st.sidebar.button("Stop Monitoring"):
    st.session_state.running = False

st.sidebar.write(
    "Monitoring Status: " +
    ("Running 🟢" if st.session_state.running else "Stopped 🔴")
)

# Generate simulated readings
if st.session_state.running:
    change = random.randint(-2, 1)
    st.session_state.battery = max(
        0, min(100, st.session_state.battery + change)
    )

battery = st.session_state.battery
voltage = round(random.uniform(11.5, 12.8), 2)
current = round(random.uniform(0.5, 3.5), 2)
temperature = round(random.uniform(25, 50), 1)

status = random.choice(["Charging", "Discharging", "Idle"])

# Battery metrics
st.subheader("Battery Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Battery Level", f"{battery}%")
col2.metric("Voltage", f"{voltage} V")
col3.metric("Current", f"{current} A")
col4.metric("Temperature", f"{temperature} °C")

st.divider()

# Status section
st.subheader("Battery Status")

col1, col2 = st.columns(2)

with col1:
    st.info(f"Battery Condition: {status}")

with col2:
    if battery < 20:
        st.error("Low Battery Alert!")
    elif temperature > 45:
        st.warning("High Temperature Alert!")
    else:
        st.success("No active alerts")

# Battery progress
st.subheader("Battery Charge Level")
st.progress(battery / 100)

# Store history
if st.session_state.running:
    st.session_state.history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Battery": battery,
        "Voltage": voltage,
        "Temperature": temperature
    })

# History graph
st.subheader("Battery Performance History")

if st.session_state.history:
    df = pd.DataFrame(st.session_state.history)

    st.line_chart(
        df.set_index("Time")[["Battery", "Voltage", "Temperature"]]
    )
else:
    st.info("Start monitoring to collect simulated readings.")

# Footer
st.divider()
st.caption(
    "Smart Battery Monitoring System | "
    "Software Prototype | Simulated Data Only"
)

# Refresh dashboard
if st.session_state.running:
    time.sleep(2)
    st.rerun()
