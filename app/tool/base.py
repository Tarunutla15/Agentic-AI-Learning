from abc import ABC, abstractmethod
from models.tool_result import ToolResult

class BaseTool(ABC):

    name: str

    @abstractmethod
    async def execute(self, query: str) -> ToolResult:
        pass