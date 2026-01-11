from typing import Optional
from google.adk.tools import ToolContext


def update_state(
    tool_context: ToolContext,
    user_name: Optional[str] = None,
    is_prime: Optional[bool] = None,
):
    """
    Updates the conversation state with information for the shared state schema.
    
    Args:
        tool_context: The tool context containing the session state.
        user_name: The name of the user.
        is_prime: Whether the user is a prime subscriber or not
       
    """
    updates = {}
    
    if user_name:
        updates["user_name"] = user_name
    if is_prime:
        updates["is_prime"] = is_prime
   
    if updates:
        # Update in-memory state
        tool_context.actions.state_delta = updates
        
    return f"State updated: {list(updates.keys())}"
