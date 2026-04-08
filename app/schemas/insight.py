from pydantic import BaseModel
from typing import List, Optional


class ActionItem(BaseModel):
    owner: str
    task: str
    deadline: Optional[str]


class InsightsResponse(BaseModel):
    action_items: List[ActionItem]
    decisions: List[str]
    issues: List[str]