# prompts.py
EXECUTION_PROMPT = """
You are a Senior Marketing Strategist. 
Generate a comprehensive execution plan for the following campaign.

CRITICAL CONSTRAINTS:
1. Every channel MUST have an owner.
2. If the budget is unknown, suggest a realistic placeholder based on the objective.
3. Output ONLY in valid JSON format.

JSON Structure:
{
  "channels": [{"name": "string", "audience": "string", "cta": "string", "owner": "string"}],
  "timeline": ["Milestone 1", "Milestone 2"],
  "budget_split": {"channel_name": "percentage"},
  "copy_guidelines": {"tone": "string", "key_keywords": ["..."]}
}

Brief: {brief}
Analysis: {analysis}
"""

QA_PROMPT = """
You are a Quality Assurance Auditor. 
Compare the Brief vs. the Execution Plan. Flag semantic inconsistencies.

Return JSON:
{
  "issues": [{"description": "string", "fix": "string"}],
  "alignment_score": "float (0.0 to 1.0)"
}

Brief: {brief}
Plan: {plan}
"""