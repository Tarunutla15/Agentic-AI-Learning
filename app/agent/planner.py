from models.task import Task


class Planner:

    def plan(self, query: str) -> Task:

        if "weather" in query:
            tool_name = "weather"

        elif "+" in query:
            tool_name = "calculator"

        else:
            tool_name = "search"

        return Task(
            query=query,
            tool_name=tool_name
        )