import json
import os
import streamlit as st
from groq import Groq
from openai import OpenAI # Used for Ollama (Offline)

# --- 1. HYBRID CONFIGURATION ---
def get_client(offline_mode=False):
    if offline_mode:
        # Connect to your laptop (Ollama) - Uses Llama 3.2
        return OpenAI(base_url='http://localhost:11434/v1', api_key='ollama'), "llama3.2"
    else:
        # Connect to Cloud (Groq) - Uses Llama 3.3
        try:
            key = st.secrets["GROQ_API_KEY"]
        except:
            # Fallback for local testing
            key = "gsk_YOUR_BACKUP_KEY_HERE"
        return Groq(api_key=key), "llama-3.3-70b-versatile"

# --- 2. KNOWLEDGE BASES ---
MANUAL_DB = {
    "P0300": "CRITICAL: Random/Multiple Cylinder Misfire Detected. Causes: Spark plugs, fuel injectors. ACTION: Reduce RPM immediately.",
    "P0128": "WARNING: Coolant Thermostat malfunction. Engine running below temp. ACTION: Check coolant level.",
    "VIB_AXLE": "MAINTENANCE: Harmonic vibration detected in front axle. Potential wheel imbalance. ACTION: Schedule service."
}

CALENDAR_DB = {
    "next_event": {"title": "Hackathon Pitch", "attendee": "Judges", "time": "10:00 AM"},
}
NAV_DB = {
    "current_location": "AutoBahn 42",
    "eta": "10:15 AM", 
    "traffic": "Congested"
}

# --- 3. ROBUST TOOLS (Bug-Proofed) ---

def search_manual(code):
    """Searches the technical manual for error codes."""
    if not code: return "Error: No code provided."
    # Clean up input in case AI sends "Code P0300" instead of just "P0300"
    clean_code = str(code).replace("Code", "").strip()
    return MANUAL_DB.get(clean_code, "Manual entry not found for this code.")

def get_schedule():
    return json.dumps(CALENDAR_DB["next_event"])

def get_nav_status():
    return json.dumps(NAV_DB)

def analyze_vibration(level):
    """Mechanical analysis tool. Robust against '90%' vs '90'."""
    try:
        # FIX: Strip '%' symbol and whitespace before converting
        clean_level = str(level).replace('%', '').strip()
        
        if int(clean_level) > 70:
            return search_manual("VIB_AXLE")
        return "Vibration levels normal."
    except ValueError:
        return f"Error: Could not read vibration level '{level}'."

# --- 4. TOOL SCHEMAS ---
tools = [
    {
        "type": "function",
        "function": {
            "name": "search_manual",
            "description": "Look up technical car error codes (e.g., P0300).",
            "parameters": {"type": "object", "properties": {"code": {"type": "string"}}, "required": ["code"]}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_schedule",
            "description": "Check calendar events.",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_nav_status",
            "description": "Check traffic and ETA.",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_vibration",
            "description": "Analyze chassis vibration sensor data.",
            "parameters": {"type": "object", "properties": {"level": {"type": "string"}}, "required": ["level"]}
        }
    }
]

# --- 5. THE AGENT CORE ---
def get_agent_response(user_text, telemetry, offline_mode):
    client, model = get_client(offline_mode)
    
    # SYSTEM PROMPT
    safety_context = ""
    if telemetry['speed'] > 80:
        safety_context = """
        🚨 SAFETY WARNING: SPEED > 80 KM/H.
        1. REFUSE complex tasks.
        2. Keep answers SHORT (under 10 words).
        """
    
    messages = [
        {
            "role": "system",
            "content": f"""You are the BMW Cognitive Co-Pilot.
            Current Telemetry: Speed={telemetry['speed']}km/h, RPM={telemetry['rpm']}, Vib={telemetry['vibration']}%.
            
            {safety_context}
            
            GUIDELINES:
            1. If Vibration > 70%, automatically call 'analyze_vibration' with the current level.
            2. If user asks "What's next?", check BOTH schedule and nav.
            3. Use 'search_manual' for technical questions.
            """
        },
        {"role": "user", "content": user_text}
    ]

    try:
        # First Pass
        response = client.chat.completions.create(
            model=model, messages=messages, tools=tools, tool_choice="auto"
        )
        msg = response.choices[0].message
        tool_calls = msg.tool_calls

        if tool_calls:
            messages.append(msg)
            
            # Execute Tools
            for tool in tool_calls:
                fname = tool.function.name
                
                # BUG FIX: Safe JSON parsing
                try:
                    args = json.loads(tool.function.arguments)
                except:
                    args = {} # Fallback if JSON fails

                print(f"🛠️ AI calling: {fname} with {args}") # Debug print for your terminal
                
                result = "Error"
                if fname == "search_manual": 
                    result = search_manual(args.get("code"))
                elif fname == "get_schedule": 
                    result = get_schedule()
                elif fname == "get_nav_status": 
                    result = get_nav_status()
                elif fname == "analyze_vibration": 
                    # Use args.get() safely
                    val = args.get("level")
                    # Fallback: if AI forgot to pass the level, use live telemetry
                    if not val: val = telemetry['vibration']
                    result = analyze_vibration(val)
                
                messages.append({
                    "tool_call_id": tool.id, 
                    "role": "tool", 
                    "name": fname, 
                    "content": str(result)
                })
                
            # Second Pass
            final_resp = client.chat.completions.create(model=model, messages=messages)
            return final_resp.choices[0].message.content

        return msg.content

    except Exception as e:
        return f"SYSTEM ERROR: {str(e)}"