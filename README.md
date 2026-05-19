# Mini Agent Runtime

A lightweight, async-based agent framework for building and executing task-oriented agents with tool integration.

## Overview

This project implements a minimal but functional agentic runtime that enables autonomous agents to:
- Understand user queries
- Plan tasks intelligently  
- Execute actions through available tools
- Maintain conversation memory

## Project Structure

```
mini_agent_runtime/
├── requirements.txt          # Project dependencies
└── app/
    ├── main.py              # Entry point and main runtime
    ├── agent/               # Core agent components
    │   ├── agent.py         # Main Agent class
    │   ├── memory.py        # Conversation memory management
    │   └── planner.py       # Task planning logic
    ├── models/              # Data models
    │   ├── state.py         # State management models
    │   ├── task.py          # Task definition
    │   └── tool_result.py   # Tool execution results
    ├── runtime/             # Runtime execution
    │   └── executor.py      # Tool executor
    └── tool/                # Available tools
        ├── base.py          # BaseTool abstract class
        ├── calculator_tool.py   # Math evaluation tool
        ├── search_tool.py       # Search simulation tool
        └── weather_tool.py      # Weather information tool
```

## Features

- **Async-first Design**: Built with Python asyncio for non-blocking execution
- **Extensible Tool System**: Easy to add new tools by extending `BaseTool`
- **Memory Management**: Maintains conversation history and context
- **Task Planning**: Intelligent planning layer to interpret user queries
- **Tool Executor**: Coordinates execution of tools based on planned tasks

## Setup

### Requirements

- Python 3.8+
- pydantic
- asyncio (built-in)

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Agent

```bash
cd app
python main.py
```

### Example

The default example in `main.py` runs a search query:

```python
result = await agent.run("search the like today?")
print(result)
```

### Creating Custom Tools

Extend the `BaseTool` class to create new tools:

```python
from tool.base import BaseTool
from models.tool_result import ToolResult

class MyTool(BaseTool):
    name = "my_tool"
    
    async def execute(self, query: str) -> ToolResult:
        # Implement your tool logic here
        result = f"Executed my_tool with: {query}"
        return ToolResult(result=result)
```

Then add it to the agent:

```python
tools = {
    "my_tool": MyTool(),
    "search": SearchTool(),
    "calculator": CalculatorTool(),
    "weather": WeatherTool()
}

executor = ToolExecutor(tools)
agent = Agent(executor)
```

## Architecture

### Agent Workflow

1. **Input**: User provides a query
2. **Memory**: Query is stored in agent memory
3. **Planning**: Planner analyzes the query and creates a task
4. **Execution**: Executor runs the appropriate tool(s)
5. **Result**: Tool result is stored in memory and returned to user

### Key Components

- **Agent**: Orchestrates the workflow between memory, planner, and executor
- **Memory**: Stores conversation history and context
- **Planner**: Converts user queries into executable tasks
- **Executor**: Manages tool execution and result handling
- **Tools**: Pluggable components that perform specific actions

## Available Tools

| Tool | Purpose |
|------|---------|
| **Calculator** | Evaluates mathematical expressions |
| **Search** | Simulates search operations (placeholder) |
| **Weather** | Provides weather information (placeholder) |

## Future Enhancements

- Multi-step task planning and execution
- Tool composition and chaining
- Advanced memory management with context windows
- Integration with external APIs
- Logging and monitoring
- Error handling and recovery

## License

MIT

## Contributing

Feel free to extend this framework by adding new tools, improving the planner, or enhancing the executor.
