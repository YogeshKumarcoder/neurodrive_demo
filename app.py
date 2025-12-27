import streamlit as st
from backend import get_agent_response

st.set_page_config(page_title="Project NEURO-DRIVE", layout="wide")

# --- SIDEBAR: TELEMETRY SIMULATOR ---
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/4/44/BMW.svg", width=50)
    st.header("⚙️ Telemetry Simulator")
    
    # Network Switch (Rule 4)
    offline_mode = st.toggle("🔌 Offline Mode (Ollama)", value=False)
    
    st.divider()
    
    # Sensor Inputs
    speed = st.slider("Vehicle Speed (km/h)", 0, 200, 40)
    rpm = st.slider("Engine RPM", 0, 8000, 2000)
    vibration = st.slider("Chassis Vibration (%)", 0, 100, 5)
    
    # Safety Indicator (Rule 1)
    if speed > 80:
        st.error("🚨 HIGH SPEED - SAFETY LOCK ACTIVE")
    else:
        st.success("✅ SAFE DRIVING MODE")

    # Pack data for backend
    telemetry = {"speed": speed, "rpm": rpm, "vibration": vibration}

# --- MAIN INTERFACE ---
st.title("BMW Cognitive Co-Pilot")
st.caption("Project NEURO-DRIVE | Team Amulate")

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User Input
if prompt := st.chat_input("Voice Command..."):
    # Display User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Get AI Response
    with st.spinner("Analyzing Road Data..."):
        response = get_agent_response(prompt, telemetry, offline_mode)
    
    # Display AI Message
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)

# --- DEBUG INFO (For Judges to see Logic) ---
with st.expander("🛠️ Developer Console (Backend Logic)"):
    st.json(telemetry)
    st.write(f"Model: {'Llama 3.2 (Local)' if offline_mode else 'Llama 3.3 (Cloud)'}")