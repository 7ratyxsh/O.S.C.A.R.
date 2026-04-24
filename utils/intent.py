import re
from utils.time_utils import get_time_response
from utils.memory import remember, recall

def detect_intent(command):
    if "stop" in command or "exit" in command:
        return "stop"

    if "hello" in command or "hi" in command:
        return "greet"

    return "unknown"

def handle_math(text):
    numbers = re.findall(r'\d+', text)
    if len(numbers) < 2:
        return None

    a, b = int(numbers[0]), int(numbers[1])

    if "plus" in text or "add" in text:
        return f"{a} plus {b} equals {a + b}, sir."
    if "minus" in text or "subtract" in text:
        return f"{a} minus {b} equals {a - b}, sir."
    if "times" in text or "multiply" in text:
        return f"{a} times {b} equals {a * b}, sir."
    if "divide" in text:
        if b == 0:
            return "Division by zero is not possible, sir."
        return f"{a} divided by {b} equals {a // b}, sir."

    return None

def handle_memory_set(text):
    # Example: remember that my laptop is dell
    cleaned = text.replace("remember that", "").strip()

    if " is " not in cleaned:
        return "Please specify what you would like me to remember, sir."

    key, value = cleaned.split(" is ", 1)
    key = key.strip()
    value = value.strip()

    remember(key, value)

    return f"I will remember that your {key} is {value}, sir."

def handle_memory_get(text):
    # Example: what is my laptop
    key = text.replace("what is my", "").strip()

    value = recall(key)

    if value:
        return f"Your {key} is {value}, sir."
    else:
        return f"I do not have that information, sir."
    