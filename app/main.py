import asyncio

from tool.search_tool import SearchTool
from tool.calculator_tool import CalculatorTool
from tool.weather_tool import WeatherTool  # Placeholder for a weather tool

from runtime.executor import ToolExecutor
from agent.agent import Agent


async def main():

    tools = {
        "search": SearchTool(),
        "calculator": CalculatorTool(),
        "weather": WeatherTool()  # Placeholder for a weather tool
    }

    executor = ToolExecutor(tools)

    agent = Agent(executor)

    result = await agent.run("search the like today?")

    print(result)


if __name__ == "__main__":
    asyncio.run(main())