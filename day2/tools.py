
import datetime

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Error in calculation"

def weather(city="Mumbai"):
    # mock data (no API needed)
    return f"Weather in {city}: Sunny, 30°C"

def summarizer(text):
    return text[:50] + "..." if len(text) > 50 else text