from backend.utils import call_llm, safe_json_loads

STRUCTURE_SYSTEM_PROMPT = """
You are a marketing strategist.

Convert the given campaign description into a structured campaign brief.

Return STRICT JSON:
{
  "campaign_name": "",
  "business_objective": "",
  "target_audience": "",
  "key_message": "",
  "channels": [],
  "budget": "",
  "timeline": "",
  "success_metrics": "",
  "constraints": ""
}
"""

def structure_brief(text):
    response = call_llm(STRUCTURE_SYSTEM_PROMPT, f"Input:\n{text}")
    return safe_json_loads(response)