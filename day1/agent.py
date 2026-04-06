
import datetime

# 1. Input Handler
def get_input():
    user_input = input("You: ")
    return user_input.lower()

# 2. Decision Logic
def decide_action(user_input):
    if "hello" in user_input:
        return "greet"
    elif "date" in user_input:
        return "date"
    elif "calculate" in user_input:
        return "calculate"
    else:
        return "unknown"

# 3. Action Execution
def execute_action(action, user_input):
    if action == "greet":
        return "Hello! How can I help you?"
    
    elif action == "date":
        return str(datetime.datetime.now())
    
    elif action == "calculate":
        try:
            expression = user_input.replace("calculate", "")
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Invalid calculation"
    
    else:
        return "Sorry, I don't understand."

# Main loop
while True:
    user_input = get_input()
    action = decide_action(user_input)
    response = execute_action(action, user_input)
    print("Agent:", response)