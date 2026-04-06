from tools import calculator, weather, summarizer

def fake_llm_decision(user_input):
    # simulate LLM thinking
    if "calculate" in user_input:
        return "calculator"
    elif "weather" in user_input:
        return "weather"
    elif "summarize" in user_input:
        return "summarizer"
    else:
        return "none"

def run():
    while True:
        user_input = input("You: ").lower()

        tool = fake_llm_decision(user_input)

        print("LOG -> Tool selected:", tool)

        if tool == "calculator":
            print("Output:", calculator(user_input.replace("calculate", "")))

        elif tool == "weather":
            print("Output:", weather())

        elif tool == "summarizer":
            print("Output:", summarizer(user_input.replace("summarize", "")))

        else:
            print("Output: Not understood")

run()