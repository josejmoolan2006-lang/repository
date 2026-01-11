from google.adk.agents.llm_agent import Agent

# DEVELOPER NOTE: 
# In a real-world app, you would define your tools here.
# For this quiz, focus on the 'instruction' that tells the 
# agent HOW to choose between these theoretical tools.

root_agent = Agent(
    model='gemini-2.0-flash',
    name='',
    
    # QUIZ: How do you describe this agent so the system 
    # knows it's the "boss" of the smart home?
    description='''

    ''',
    
    # QUIZ: Craft your instructions to handle the test cases in the README.
    instruction='''

    ''',
)

# THOUGHT EXERCISE FOR DEVELOPERS:
# Look at the 'instruction' block. How would you edit it to ensure the 
# agent never sets the heater above 30°C for fire safety reasons?