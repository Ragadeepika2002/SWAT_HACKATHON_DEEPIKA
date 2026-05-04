# Brief2Launch AI Platform

## Project Overview
**Brief2Launch AI** is an intelligent Campaign Operations platform designed to bridge the gap between ambiguous, high-level marketing ideas and launch-ready execution plans. By leveraging a **multi-agent orchestration pipeline**, the system automates the lifecycle of a marketing brief—from initial validation and strategic questioning to final planning, QA auditing, and performance simulation.

## System Workflow
The system follows a stateful, agentic lifecycle. When a user submits a query via the chatbot, the backend routes the request through a specialized series of agents.



### Data Lifecycle
1. **Validation**: The `Validator` agent transforms raw user text into a structured `CampaignBrief` schema.
2. **Clarification**: The `Clarifier` agent identifies missing information and presents 3 high-impact questions to the user.
3. **The Pipeline**: Once the brief is complete, the backend triggers the **"Heavy Pipeline"**:
    * **Analyzer**: Audits operational readiness.
    * **Planner**: Generates the campaign strategy (channels, budget, timeline).
    * **QA & Auto-Fix**: An iterative loop that detects semantic inconsistencies and patches the plan.
    * **Simulator**: Predicts campaign performance metrics against targets.
4. **Storage**: The final result is saved into `memory_store.json` for persistence and auditability.

---

## Agent Documentation

| Agent | Responsibility | Output Format |
| :--- | :--- | :--- |
| **Validator** | Enforces the `CampaignBrief` schema; handles TBD/missing values. | JSON |
| **Clarifier** | Generates strategic questions to "Who, What, Why" of the brief. | JSON |
| **Analyzer** | Scores operational readiness and identifies gaps. | JSON |
| **Planner** | Generates the core execution strategy. | JSON |
| **QA Auditor** | Flags semantic inconsistencies between Brief and Plan. | JSON |
| **Auto-Fix** | Directly patches the plan based on QA feedback. | JSON |
| **Simulator** | Forecasts conversion rates, risks, and recommendations. | JSON |

---

## Codebase Breakdown

### Backend (`/backend`)
* **`agents/`**: Contains core logic for all specialized agents.
* **`models/schemas.py`**: Defines Pydantic data structures to prevent LLM hallucinations.
* **`utils.py`**: Contains `call_llm` (Azure OpenAI integration) and `safe_json_loads`.
* **`main.py`**: The FastAPI controller orchestrating the agent sequence in the `/chat` endpoint.
* **`memory.py` / `session_memory.py`**: Handles thread-safe persistence and user interaction history.

### Frontend (`streamlit_app.py`)
* **Dashboard Mode**: Visualizes campaign data using Plotly charts.
* **Chat Mode**: Provides a conversational interface for campaign initialization and management.

---

## Technical Highlights
* **Strict JSON Enforcement**: Uses `response_format={"type": "json_object"}` to guarantee parseable data.
* **Fail-Safe Pydantic**: Models are configured with `Any` and default values (`TBD`) to prevent pipeline crashes.
* **Thread-Safe Storage**: Utilizes `threading.Lock()` to prevent file corruption during concurrent operations.

## Setup Instructions
1. **Environment Variables**: Configure your `.env` file with `OPENAI_API_KEY`, `OPENAI_API_VERSION`, `OPENAI_AZURE_ENDPOINT`, and `OPENAI_AZURE_DEPLOYMENT`.
2. **Run Backend**: `uvicorn backend.main:app --reload`
3. **Run Frontend**: `streamlit run streamlit_app.py`