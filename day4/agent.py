import re

def extract_numbers(text):
    return list(map(int, re.findall(r'\d+', text)))

def compute_average(numbers):
    return sum(numbers) / len(numbers)

def summarize(result):
    return f"The average is {result}, which represents the central value."

def run():
    while True:
        user_input = input("You: ")

        print("Step 1: Extract numbers")
        nums = extract_numbers(user_input)
        print(nums)

        print("Step 2: Compute average")
        avg = compute_average(nums)
        print(avg)

        print("Step 3: Summarize")
        summary = summarize(avg)
        print(summary)

run()