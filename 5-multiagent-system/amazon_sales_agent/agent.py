from google.adk.agents.llm_agent import Agent
from .subagents.product_discovery_agent import product_discovery_agent
from .subagents.purchase_agent import purchase_agent
from .subagents.logistics_agent import logistics_agent
from .tools import update_state

amazon_sales_agent = Agent(
    name="amazon_sales_primary",
    model="gemini-2.0-flash",
    description="Primary Amazon Sales Agent and Router",
    instruction="""
    You are the lead Amazon Sales Agent. Your role is to greet the user, get the required inputs and route their needs to the specialized sub-agents.
    You can ask the user for inputs and set the session state before delegation.
    Inputs
    - User Name: user_name (Ask for the name of the user)
    - Prime Member Status: is_prime (Ask if the user is a prime subsriber)

    Update the state using the `update_state` tool.
    **Routing Logic:**
    - If the user is looking for a gift, a specific item, or a recommendation -> Delegate to `product_discovery`.
    - If the user wants to buy, check their cart, or pay -> Delegate to `purchase_checkout`.
    - If the user asks "Where is my stuff?" or "When will this arrive?" -> Delegate to `logistics_shipping`.


    Always maintain the helpful, "customer-obsessed" tone of Amazon. If a request is vague, ask clarifying questions before delegating.
    """,
    sub_agents=[product_discovery_agent, purchase_agent, logistics_agent],
    tools=[update_state],
)


root_agent=amazon_sales_agent