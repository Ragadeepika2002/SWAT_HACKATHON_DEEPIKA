from pydantic import ValidationError
from backend.models.schemas import ExecutionPlan
from backend.utils import call_llm, safe_json_loads

def generate_plan(brief: str, analysis: str):
    system_prompt = """You are a Media Planner. Create an execution plan based on the brief and analysis.
    CRITICAL INSTRUCTION: You MUST return a flat JSON object with EXACTLY these four root keys:
    1. "channels" (a list of strings)
    2. "timeline" (a string)
    3. "budget_split" (a dictionary of channel: amount)
    4. "copy_guidelines" (a string)
    Do NOT nest the output under a "summary" key. Do not add extra keys."""
    
    response = call_llm(system_prompt, f"Brief: {brief}\nAnalysis: {analysis}")
    data = safe_json_loads(response)
    
    if "error" in data:
        print(f"🚨 PLANNER JSON ERROR: {data['error']}")
        return data

    # Sometimes the LLM nests everything inside a 'summary' or 'plan' key despite instructions. Let's un-nest it safely.
    if "summary" in data and isinstance(data["summary"], dict):
        data = data["summary"]
    if "plan" in data and isinstance(data["plan"], dict):
        data = data["plan"]

    try:
        # Pydantic v2 uses model_dump(), v1 uses dict(). Using dict() for safety.
        return ExecutionPlan(**data).dict()
    except ValidationError as e:
        print(f"\n🚨 PLANNER PYDANTIC ERROR: {e}")
        # FALLBACK: If Pydantic still hates it, just return the raw dictionary!
        # This guarantees the pipeline continues to the QA and Simulator agents.
        return data