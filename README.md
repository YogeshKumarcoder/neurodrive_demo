# 🏎️ Project NEURO-DRIVE: The BMW Cognitive Co-Pilot
> **Team Amulate** | *Hackathon Submission*

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Llama 3](https://img.shields.io/badge/AI-Llama_3.3_&_3.2-meta)

## 🌟 The Problem
Modern vehicles are data centers on wheels, but drivers are overwhelmed. Trying to read a calendar invite or decipher an engine error code while driving at 100 km/h is dangerous. 

Existing voice assistants are too generic—they don't understand the **car's physical state** or the **driver's safety context**.

## 💡 Our Solution
**NEURO-DRIVE** is an Agentic AI that acts as a centralized brain for the vehicle. It aggregates **Telemetry**, **Productivity**, and **Diagnostics** into a single safety-first interface.

### 🏁 Key Features (The 4 Rules)
1.  **🚨 Safety Override Protocol:** * If `Speed > 80 km/h`, the AI **refuses** complex cognitive tasks (e.g., reading long emails) to keep the driver focused.
2.  **🔧 Mechanical Empathy (RAG):** * Translates cryptic OBD-II error codes (e.g., `P0300`) into plain English advice using a vector search of the Technical Manual.
    * *Example:* "Cylinder Misfire detected. Reduce RPM."
3.  **📅 Proactive Executive Assistant:** * Doesn't just read the calendar; it compares **Meeting Time** vs. **Live Traffic ETA**. 
    * If you are late, it *proactively* offers to message the attendee.
4.  **🔌 Hybrid Resilience (Offline Mode):** * Seamlessly switches between **Groq Cloud (Llama 3.3)** for complex reasoning and **Local Ollama (Llama 3.2)** for offline reliability in tunnels/dead zones.

---

## 🛠️ Tech Stack
* **Frontend:** Streamlit (Python)
* **Cloud Brain:** Llama 3.3 70B (via Groq API) - *High Intelligence*
* **Edge Brain:** Llama 3.2 3B (via Ollama) - *Offline/Low Latency*
* **Logic:** Python Function Calling (Agentic Workflow)

---

## 🚀 How to Run Locally

### Prerequisites
1.  **Python 3.9+** installed.
2.  **Ollama** installed (for offline mode).
    * Run `ollama run llama3.2` in your terminal to download the edge model.

### Installation
1.  Clone the repository:
    ```bash
    git clone [https://github.com/your-username/neuro-drive.git](https://github.com/your-username/neuro-drive.git)
    cd neuro-drive
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up API Keys:
    * Create a `.streamlit/secrets.toml` file (or set via OS environment variables):
    ```toml
    GROQ_API_KEY = "gsk_your_key_here"
    ```

### Running the App
```bash
streamlit run app.py
APPLE