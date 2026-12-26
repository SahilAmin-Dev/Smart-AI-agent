	# Contains tools such as calculator and summarizer.
from llm import ask_llm


def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"

        return a / b

    else:
        return "Invalid operation"


def summarizer(text):

    prompt = f"""
    Summarize the following text in simple words:

    {text}
    """

    return ask_llm(prompt)