from .base import BaseTool
from models.tool_result import ToolResult

class WeatherTool(BaseTool):

    name = "weather"

    async def execute(self, query: str) -> ToolResult:
        # Simulate fetching weather information (replace with actual API call)
        result = f"Weather information for '{query}'"
        return ToolResult(tool_name=self.name, result=result, success=True)