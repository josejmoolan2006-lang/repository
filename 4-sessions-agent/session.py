import uuid
import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agent import root_agent

load_dotenv()

async def main():
    # 1. Initialize the Session Service
    session_service = InMemorySessionService()

    initial_state = {
        "user_name": "Kgk",
        "interests": "likes to read and watch anime"
    }

    APP_NAME = "Kgk Bot"
    USER_ID = "kgk"
    SESSION_ID = str(uuid.uuid4())

    # 2. Await the creation of the session
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        state=initial_state,
        session_id=SESSION_ID
    )

    # 3. Initialize the Runner
    runner = Runner(
        app_name=APP_NAME,
        agent=root_agent,
        session_service=session_service
    )

    new_message = types.Content(
        role="user", 
        parts=[types.Part(text="What is Kgk's interest?")]
    )

    print(f"--- Starting Session: {SESSION_ID} ---")

    # 4. Use the async runner
    # Note: We use run_async() when inside an async function
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=new_message,
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                print(f"Final Response: {event.content.parts[0].text}")

    print("\n==== Session Event Exploration ====")
    
    # 5. Await the retrieval to check the final state
    session = await session_service.get_session(
        app_name=APP_NAME, 
        user_id=USER_ID, 
        session_id=SESSION_ID
    )

    print("=== Final Session State ===")
    for key, value in session.state.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    # Start the event loop once and run everything inside it
    asyncio.run(main())