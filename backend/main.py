from fastapi import FastAPI, Body
from pydantic import BaseModel

# Importing the agent logic
from backend.agents.structurer import structure_brief
from backend.agents.clarifier import generate_questions
from backend.agents.analyzer import analyze_brief
from backend.agents.planner import generate_plan
from backend.agents.qa import run_qa
from backend.agents.simulator import simulate
from backend.agents.auto_fix import auto_fix_plan
from backend.agents.validator import validate_brief

from backend.session_memory import create_session, get_session, update_history
from backend.memory import save_campaign
from typing import List, Dict, Any
import json
app = FastAPI()

class ChatInput(BaseModel):
    session_id: str = None
    message: str

# Add this to backend/main.py
@app.get("/campaigns/all")
def get_all_campaigns():
    try:
        # Update this path if your dataset.json is located elsewhere
        with open("data/dataset.json", "r") as f:
            data = json.load(f)
            return {"campaigns": data}
    except Exception as e:
        return {"campaigns": [], "error": str(e)}

# 2. New Endpoint for the Dynamic Summary Button
@app.post("/summarize")
def summarize_data(data: List[Dict[str, Any]] = Body(...)):
    try:
        # Truncate data to avoid token limits
        data_str = str(data)[:3000] 
        
        # 🔹 FIX: Added the word "JSON" to satisfy OpenAI's strict requirement
        system_prompt = "You are a Chief Marketing Officer's AI Copilot. Write concise summaries. You MUST respond in JSON format."
        
        # 🔹 FIX: Explicitly told the LLM what JSON structure to return
        user_prompt = f"Write a 3-sentence executive summary. Mention the overall budget, primary channels, and overarching goals based on this data: {data_str}. Return a JSON object EXACTLY like this: {{\"summary\": \"your summary text here\"}}"
        
        # Call your LLM
        from backend.utils import call_llm, safe_json_loads
        raw_response = call_llm(system_prompt, user_prompt)
        
        # Parse the JSON returned by the LLM
        parsed_data = safe_json_loads(raw_response)
        
        # Extract the text safely
        summary_text = parsed_data.get("summary", str(parsed_data))
        
        return {"summary": summary_text}
    except Exception as e:
        import traceback
        print("🚨 SUMMARIZE CRASHED:")
        print(traceback.format_exc())
        return {"summary": f"Could not generate summary: {str(e)}"}

# 🆕 New endpoint to get campaign names for the sidebar filter
@app.get("/campaigns")
def get_campaigns():
    try:
        with open("data/dataset.json", "r") as f:
            data = json.load(f)
            # Extract just the names for the dropdown
            return {"campaigns": [c["campaign_name"] for c in data]}
    except Exception as e:
        return {"campaigns": [], "error": str(e)}



@app.get("/campaign/{name}")
def get_campaign_details(name: str):
    import json
    with open("data/dataset.json", "r") as f:
        data = json.load(f)
        # Find the specific campaign object
        campaign = next((c for c in data if c["campaign_name"] == name), None)
        return {"campaign": campaign}



@app.post("/start")
def start():
    return {"session_id": create_session()}

@app.post("/chat")
def chat(input: ChatInput):
    session_id = input.session_id or create_session()
    session = get_session(session_id)
    update_history(session_id, "user", input.message)

    # 🔹 STEP 1: Process and Validate Initial Brief
    if "brief" not in session:
        # Use the Validator Agent to enforce the CampaignBrief schema
        validated_brief = validate_brief(input.message)
        
        # Handle validation errors gracefully
        if "error" in validated_brief:
            return {"type": "error", "message": "Invalid brief format", "details": validated_brief}
            
        session["brief"] = validated_brief
        
        # Generate clarifying questions for the manager
        questions = generate_questions(str(validated_brief))
        session["questions"] = questions.get("questions", [])
        
        return {
            "session_id": session_id,
            "type": "questions",
            "data": questions
        }

    # 🔹 STEP 2: Process Answers & Run Agentic Pipeline
    if "answers" not in session:
        session["answers"] = input.message
        brief = session["brief"]
        
        # Merge the user's new answers into the brief context
        brief["clarifications"] = input.message

        try:
            # We wrap the heavy agent pipeline in a try-except so the server doesn't crash
            analysis = analyze_brief(str(brief))
            plan = generate_plan(str(brief), str(analysis))
            qa_initial = run_qa(str(brief), str(plan))
            improved_plan = auto_fix_plan(str(brief), str(plan), str(qa_initial))
            final_qa = run_qa(str(brief), str(improved_plan))
            final_impact = simulate(improved_plan)

            # Audit Trail: Save to persistent memory
            result_payload = {
                "brief": brief,
                "plan": improved_plan,
                "qa": final_qa,
                "impact": final_impact
            }
            save_campaign(result_payload)

            return {
                "session_id": session_id,
                "type": "result",
                "data": {
                    "plan": improved_plan,
                    "qa": final_qa,
                    "impact": final_impact
                }
            }
        except Exception as e:
            import traceback
            # This prints the full, exact error to your terminal so you can debug it
            print("🚨 PIPELINE CRASHED:")
            print(traceback.format_exc())
            
            # This returns a safe JSON error to Streamlit so the UI doesn't break
            return {
                "session_id": session_id, 
                "type": "error", 
                "message": f"Agent Pipeline Failed: {str(e)}"
            }

    return {"session_id": session_id, "type": "done", "message": "Campaign already generated."}
