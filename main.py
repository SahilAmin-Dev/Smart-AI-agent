from llm import ask_llm
from agent import choose_tool, execute_tool

question = input("Ask me something: ")

action = choose_tool(question)

result = execute_tool(action, question)

print("Result:", result)