import os
from typing import Final

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_MODEL: Final = "gpt-4o-mini"


@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic arithmetic calculations with numbers"""
    print("Tool [calculator] has been called")
    return f"The sum of {a} and {b} is {a + b}"

@tool
def say_hello(name: str) -> str:
    """Useful for greeting a user"""
    print("Tool [say_hello] has been called")
    return f"Hi {name}"


def print_model_response(chunk):
    if "model" in chunk and "messages" in chunk["model"]:
        for message in chunk["model"]["messages"]:
            print(message.content, end="")


def main():
    model = ChatOpenAI(temperature=0, model=OPENAI_MODEL)

    tools = [calculator, say_hello]
    agent_executor = create_agent(model, tools)

    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input == "quit":
            break

        print("\nAssistant: ", end="")

        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            print_model_response(chunk)


if __name__ == "__main__":
    main()
