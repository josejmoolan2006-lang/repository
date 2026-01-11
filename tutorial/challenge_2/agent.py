import os
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# ============================================================
# 1. MODEL SETUP 
# ============================================================


API_KEY = os.getenv("OPENAI_API_KEY")   

model = LiteLlm(
    model="openrouter/openai/gpt-4o",
    api_key=API_KEY,
)

# ============================================================
# 2. TOOL DEFINITION 
# ============================================================

def check_book_inventory(title: str = None, author: str = None):


    inventory = {
        "the hobbit": "In Stock",
        "1984": "Checked Out",
        "the great gatsby": "In Stock"
    }

    status = inventory.get(title.lower() if title else "", "Unknown")
    return f"The book '{title}' is currently {status}."


# ============================================================
# 3. AGENT DEFINITION 
# ============================================================

library_agent = Agent(
    name="library_pro",
    model=model,
    description="An assistant for the City Library.",

    instruction="""
    You are a Librarian.

    - If a user asks about book availability, use the inventory tool.
    - Otherwise answer normally.
    """,

    tools=[],  
)


# ============================================================
# 4. TEST PROMPT
# ============================================================

# "Is '1984' available?"
# the agent will never call it because of the above issues.
