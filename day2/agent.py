# day2/agent.py

from tools import calculator, weather, summarizer

def decide_tool(user_input):
    if "calculate" in user_input:
        return "calculator"
    elif "weather" in user_input:
        return "weather"
    elif "summarize" in user_input:
        return "summarizer"
    else:
        return "none"

def run_agent():
    while True:
        user_input = input("You: ").lower()

        tool = decide_tool(user_input)

        if tool == "calculator":
            expression = user_input.replace("calculate", "")
            print("Agent:", calculator(expression))

        elif tool == "weather":
            print("Agent:", weather())

        elif tool == "summarizer":
            text = user_input.replace("summarize", "")
            print("Agent:", summarizer(text))

        else:
            print("Agent: I don't understand")

run_agent()