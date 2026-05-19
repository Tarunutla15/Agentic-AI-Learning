class ToolExecutor:

    def __init__(self, tools):
        self.tools = tools

    async def execute(self, task):

        tool = self.tools.get(task.tool_name)

        if not tool:
            raise ValueError("Tool not found")

        return await tool.execute(task.query)