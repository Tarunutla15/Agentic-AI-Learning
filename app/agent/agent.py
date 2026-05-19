from agent.memory import Memory
from agent.planner import Planner

class Agent:
    def __init__(self, executor):
        self.memory = Memory()
        self.planner = Planner()
        self.executor = executor

    async def run(self, query: str):
        self.memory.add(f"User: {query}")

        task = self.planner.plan(query)

        result = await self.executor.execute(task)

        self.memory.add(f"Agent: {result.result}")

        return result.result