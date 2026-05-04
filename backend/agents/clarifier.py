from backend.utils import call_llm, safe_json_loads

CLARIFIER_SYSTEM_PROMPT = """
You are a Lead Campaign Strategist. 
Your goal is to surface hidden assumptions in the brief.
Ask 3 high-impact questions that clarify the 'Who, What, and Why'.
Return JSON: {"questions": [{"id": "budget_clarity", "question": "..."}, ...]}
"""

def generate_questions(brief):
    prompt = f"Given this brief, what 3 things do you need to know to build a winning plan? Brief: {brief}"
    return safe_json_loads(call_llm(CLARIFIER_SYSTEM_PROMPT, prompt))