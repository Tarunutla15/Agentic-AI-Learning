from pydantic import BaseModel

class Task(BaseModel):
    query: str
    tool_name: str