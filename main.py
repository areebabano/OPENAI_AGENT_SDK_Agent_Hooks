# ----------------------------- Lifecycles Hooks --------------------------------------

import os

from dotenv import load_dotenv

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Agent,
    function_tool,
    Runner
)

from my_hooks.agent_hooks import MyAgentHooks

load_dotenv()

os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL
)

model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

@function_tool
async def greet() -> str:
    print("--------------------Greet Calling--------------------\n")
    """Greeting"""
    return "Hello! how are you?"

greet_agent: Agent = Agent(
    name="Greet Agent",
    instructions="You are a Greeting Assistant. always use greet tool.",
    model=model,
    hooks=MyAgentHooks(),
    tools=[greet]
)

agent: Agent = Agent(
    name="Assistant",
    instructions="You are a helpful Assistant",
    model=model,
    hooks=MyAgentHooks(),
    # handoffs=[greet_agent]
    # tools=[greet]
)
    
result: Runner = Runner.run_sync(
    agent,
    "Hy! How are You?",
    context={"id": "1"}
)

print(result.final_output)

