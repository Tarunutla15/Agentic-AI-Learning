from pydantic import BaseModel
from typing import List

class AgentState(BaseModel):
    current_task: str
    history: List[str]