# 🏢 BoardRoomAI: Virtual Executive Team Simulator

BoardRoomAI is a multi-agent executive team simulator built using **Python, Streamlit, and Groq API (Llama-3.1-70b)**. The application simulates a corporate board of directors meeting where 6 specialized C-suite agents debate a business expansion initiative, calculate key feasibility indices, and allow a final CEO agent to deliver a binding decision.

---

## 🚀 Key Features

*   **7 Specialized AI Agents**:
    1.  🔵 **Market Researcher**: Models TAM capacity, CAGR growth, and customer segment metrics.
    2.  🟡 **Competitive Intelligence**: Maps incumbent concentrations, market share, and voids.
    3.  ⚖️ **General Counsel**: Evaluates regulatory permit schedules and international legal compliance.
    4.  ⚙️ **Chief Operations Officer (COO)**: Analyzes supply chain logistics and talent availability.
    5.  🔴 **Chief Risk Officer (CRO)**: Assesses geopolitical, currency, and macro-economic friction.
    6.  💰 **Chief Financial Officer (CFO)**: Compiles capital allocation efficiency, Net Present Value, and payback.
    7.  🎯 **Chief Executive Officer (CEO)**: Synthesizes board reports to deliver the final strategic decision.
*   **Consensus Analytics Engine**: Automatically computes Opportunity Score, Risk Mitigation Index, Market Readiness, and Financial Feasibility by aggregating weighted agent outputs.
*   **Interactive Meeting Simulation**: Displays a real-time, sequential board debate transcript alongside confidence updates and agent thinking/speaking indicators.
*   **Aesthetic CSS Theme**: Premium, modern glassmorphic dark design utilizing Outfit/Inter typography, cyan/gold color accents, and customized background image scaling.
*   **Session Records persistence**: Auto-saves completed boardroom simulations to local disk JSON and loads them directly from the landing page.
*   **ReportLab PDF Compiler**: Creates beautiful, typeset executive briefings directly in memory for instant download.

---

## 📂 Project Directory Structure

```
boardroom-ai/
├── main.py                          # Main Streamlit app (4-page router, page state management)
├── config.py                        # Centralized configuration & Groq LLM setup
├── agents/
│   ├── __init__.py
│   ├── researcher_agent.py          # 🔵 Market Research Agent (TAM, Growth, Segments)
│   ├── competitor_agent.py          # 🟡 Competitive Intelligence Agent (Share, Gaps)
│   ├── legal_agent.py               # ⚖️ Legal & Regulatory Agent (Compliance, Risks)
│   ├── operations_agent.py          # ⚙️ Operations Agent (Infrastructure, Staffing)
│   ├── risk_agent.py                # 🔴 Risk Management Agent (Market, Political, Currency)
│   ├── cfo_agent.py                 # 💰 CFO Agent (ROI, NPV, Break-even, Capital)
│   └── ceo_agent.py                 # 🎯 CEO Agent (Final decision: ENTER / DELAY / REJECT)
├── services/
│   ├── __init__.py
│   ├── boardroom_orchestrator.py    # Sequences analysis, simulates boardroom conversation
│   ├── consensus_engine.py          # Calculates scores (Opportunity, Risk, Market, Financial)
│   ├── report_generator.py          # Modern PDF generator using ReportLab
│   └── session_manager.py           # Handles session persistence to disk
├── ui/
│   ├── __init__.py
│   ├── styles.py                    # Elegant, state-of-the-art dark theme custom CSS
│   └── components.py                # Reusable UI cards, loading indicators, custom widgets
├── data/
│   └── sessions/                    # JSON session logs directory
├── requirements.txt                 # Project dependencies
├── .env                             # Environment keys
└── README.md                        # Documentation
```

---

## 🛠️ Step-by-Step Installation

1.  **Clone / Download the Directory**
    Ensure all files are placed in your working folder `c:\Users\muska\OneDrive\Desktop\BoardRoomAI`.

2.  **Install System Dependencies**
    Open your terminal/command prompt and run:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Groq API Key**
    Open the `.env` file and replace the placeholder API key with your actual Groq key:
    ```ini
    GROQ_API_KEY=gsk_your_actual_key_here
    GROQ_MODEL=llama-3.1-70b-versatile
    ```
    *Note: If no key is configured, the application will automatically enter **Simulation Mode**, utilizing high-quality mock heuristic generators so you can pressure-test and demo the complete UI experience without any API network requirements!*

4.  **Launch the Streamlit App**
    Run the application using the following command:
    ```bash
    streamlit run main.py
    ```

5.  **Open in Browser**
    Streamlit will host the app and automatically open:
    `http://localhost:8501`

---

## 🛡️ Heuristics & Failover Protection

We have integrated multi-tiered safety systems to ensure the application **never crashes**:
*   **Automatic Simulation Mode**: Triggers high-fidelity mock generators if the Groq API key is missing or set to a placeholder, producing realistic and detailed analyses customized to the inputs.
*   **Model Fallback**: If the default model `llama-3.1-70b-versatile` is deprecated or unavailable, the caller automatically rolls over to active models (like `llama3-70b-8192`) with retry limits.
*   **Sanitization Parsers**: Sanitizes JSON markdown enclosures (such as ```json ... ``` blocks) returned by LLMs to guarantee seamless parsing.
