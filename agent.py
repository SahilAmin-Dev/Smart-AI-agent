# Handles agent decisions and execution.
import json
from tools import calculator, summarizer

from llm import ask_llm

def choose_tool(question):

    prompt = f"""
    Understand the user's request and choose the appropriate tool.

    Available tools:

    1. calculator:
        Use whenever the user requests a mathematical calculation.
    
        Understand different ways of expressing operations.
    
        Convert them into these standardized operation names:
    
        - Addition: "add"
        - Subtraction: "subtract"
        - Multiplication: "multiply"
        - Division: "divide"
    
        Examples:
        - "Add 10 and 20" → "add"
        - "Find the sum of 10 and 20" → "add"
        - "What is 10 plus 20?" → "add"
        - "Multiply 5 by 4" → "multiply"
        - "Find the product of 5 and 4" → "multiply"
        If the user provides an incomplete calculation:
                
                - Do not guess missing numbers.
                - If either number is missing, return:
                {{"tool": "clarification", "message": "Please provide the missing number."}}
                
                - Only select calculator when both numbers are available.
    
        Never return mathematical symbols such as +, -, *, or /.
    
        Return:
        tool, a, b, operation
       

    2. summarizer:
       Use when the user wants to summarize text.
       Return:
       tool

    User request: {question}

    Return only valid JSON.
    Do not include explanations or markdown.
    """

    response = ask_llm(prompt)

    try:
        action = json.loads(response)
    
    except json.JSONDecodeError:
        print("Error: LLM returned invalid JSON.")
        return None
    print("DEBUG RESPONSE:", action)

    return action


def execute_tool(action, question):

    if action["tool"] == "calculator":

        required_fields = ["a", "b", "operation"]

        for field in required_fields:
            if field not in action:
                return f"Error: Missing required field: {field}"
            if not isinstance(action["a"], (int, float)):
                return "Error: First number must be numeric."
            
            if not isinstance(action["b"], (int, float)):
                return "Error: Second number must be numeric."

        result = calculator(
            action["a"],
            action["b"],
            action["operation"]
        )

    elif action["tool"] == "summarizer":

        result = summarizer(question)

    else:
        result = "Unknown tool selected"

    return result