import os

from dotenv import load_dotenv
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from pydantic_ai import Agent
from utils.tools import tools

load_dotenv()

GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
provider = GoogleProvider(api_key=GEMINI_API_KEY)
model = GoogleModel(model_name=GEMINI_MODEL_NAME, provider=provider)


system_prompt = """
你是一个经验丰富的程序员
"""
agent = Agent(model=model, tools=tools, system_prompt=system_prompt)


def main():
    history = []
    while True:
        user_input = input("请输入: ")
        resp = agent.run_sync(user_input, message_history=history)
        history = list(resp.all_messages())
        print(resp.output)

if __name__ == "__main__":
    main()