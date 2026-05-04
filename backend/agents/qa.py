from backend.utils import call_llm, safe_json_loads

QA_SYSTEM_PROMPT = """
You are a Quality Assurance Auditor. 
Compare the Brief vs. the Execution Plan. Flag semantic inconsistencies.

Return JSON:
{
  "issues": [{"description": "string", "fix": "string"}],
  "alignment_score": "float (0.0 to 1.0)"
}
"""

def run_qa(brief, plan):
    user_prompt = f"Brief: {brief}\nPlan: {plan}"
    response = call_llm(QA_SYSTEM_PROMPT, user_prompt)
    return safe_json_loads(response)