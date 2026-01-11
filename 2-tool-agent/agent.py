import os
import random

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# https://docs.litellm.ai/docs/providers/openrouter
model = LiteLlm(
    model="openrouter/openai/gpt-4.1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def get_motivational_quote():
    """Returns an inspiring quote to boost morale."""
    quotes = [
        "Believe you can and you're halfway there.",
        "The only way to do great work is to love what you do.",
        "Don't watch the clock; do what it does. Keep going.",
        "You are enough just as you are.",
        "Success is not final, failure is not fatal: it is the courage to continue that counts.",
        "Act as if what you do makes a difference. It does.",
        "Dream big and dare to fail."
    ]
    return random.choice(quotes)


root_agent = Agent(
    name="motivational_coach",
    model=model,
    description="A supportive life coach agent",
    instruction="""
    You are a supportive life coach. 
    When a user expresses doubt, sadness, or needs a boost, use the tool `get_motivational_quote` to provide inspiration.
    Always be empathetic and encouraging.
    """,
    tools=[get_motivational_quote],
)