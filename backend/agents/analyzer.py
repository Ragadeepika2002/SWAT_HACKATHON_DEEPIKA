from backend.utils import call_llm, safe_json_loads

ANALYZER_SYSTEM_PROMPT = """
You are a Senior Marketing Analyst. Evaluate the campaign brief for operational readiness.
Return JSON with:
{
  "readiness_score": 0-10,
  "gaps": ["list of missing details"],
  "strength": "Brief summary of the strongest point",
  "recommended_focus": "One area to emphasize in the execution plan"
}
"""

def analyze_brief(brief):
    # Pass brief as a string; force the LLM to analyze internal logic
    prompt = f"Analyze this brief: {brief}"
    response = call_llm(ANALYZER_SYSTEM_PROMPT, prompt)
    return safe_json_loads(response)