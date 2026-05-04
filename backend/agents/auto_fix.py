from backend.utils import call_llm, safe_json_loads

AUTO_FIX_SYSTEM_PROMPT = """
You are a Campaign QA Auditor. 
1. Review the current execution plan against the provided QA issues.
2. Directly apply fixes to the plan.
3. If a constraint in the brief is violated, prioritize the brief over the original plan.
Return ONLY valid JSON (the improved execution plan).
"""

def auto_fix_plan(brief, plan, qa):
    # Use f-strings for readability, but rely on the system prompt for constraint enforcement
    prompt = f"Brief: {brief}\n\nCurrent Plan: {plan}\n\nQA Issues to fix: {qa}"
    response = call_llm(AUTO_FIX_SYSTEM_PROMPT, prompt)
    return safe_json_loads(response)