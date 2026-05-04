from pydantic import ValidationError
from backend.models.schemas import CampaignBrief
from backend.utils import call_llm, safe_json_loads

def validate_brief(user_text):
    system_prompt = """You are a Data Validator. Convert the user's raw text into a JSON object matching the CampaignBrief schema.
    CRITICAL INSTRUCTION: If a piece of information is missing, do NOT invent it. 
    Use "TBD" for missing string fields, [] for missing lists, and null for missing numbers. Do not nest the JSON."""
    
    response = call_llm(system_prompt, f"Structure this: {user_text}")
    data = safe_json_loads(response)
    
    if "error" in data:
        return data
        
    try:
        # Print the data to your terminal so you can debug what the LLM generated!
        print("\n--- LLM RAW VALIDATOR OUTPUT ---")
        print(data)
        print("--------------------------------\n")
        
        # Pydantic v2 uses model_dump(), v1 uses dict(). Using dict() for safety.
        return CampaignBrief(**data).dict()
    except ValidationError as e:
        print(f"\n🚨 PYDANTIC ERROR: {e}\n")
        return {"error": "Invalid brief format", "details": str(e)}