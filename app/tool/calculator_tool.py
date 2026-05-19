from .base import BaseTool
from models.tool_result import ToolResult

class CalculatorTool(BaseTool):

    name = "calculator"

    async def execute(self, query: str) -> ToolResult:
        try:
            # Evaluate the mathematical expression safely
            result = eval(query, {"__builtins__": None}, {})
            return ToolResult(tool_name=self.name, result=str(result), success=True)
        except Exception as e:
            return ToolResult(tool_name=self.name, result=str(e), success=False)