

# Day 2: Tool-Using Agent

## Objective
To extend the agent by integrating external tools (functions).

## What I Built
An agent that:
- Uses separate tools for tasks
- Decides which tool to use based on user input

## Tools Implemented
- Calculator
- Weather (mock data)
- Text Summarizer

## Structure
- tools.py → contains all functions
- agent.py → controls logic and tool selection

## How It Works
User input → Tool selection → Tool execution → Output

## Files
- agent.py
- tools.py

## How to Run
```bash
python3 agent.py