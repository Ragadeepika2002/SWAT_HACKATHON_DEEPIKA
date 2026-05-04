from pydantic import BaseModel
from typing import List, Dict, Optional , Any




class CampaignBrief(BaseModel):
    # Using 'Any' prevents crashes if the LLM puts a string where a number should be
    campaign_name: Any = "TBD"
    business_objective: Any = "TBD"
    target_audience: Any = "TBD"
    key_message: Any = "TBD"
    channels: List[Any] = []
    budget: Any = None
    timeline: Any = "TBD"
    success_metrics: Any = "TBD"
    constraints: Any = "None"

class Channel(BaseModel):
    name: str
    audience: str
    content_type: str
    cta: str
    timeline: List[str]
    owner: str


class ExecutionPlan(BaseModel):
    # Using 'Any' and defaults stops Pydantic from crashing if the LLM hallucinates the keys
    channels: Any = []
    timeline: Any = "30 days"
    budget_split: Any = {}
    copy_guidelines: Any = "Standard best practices apply."