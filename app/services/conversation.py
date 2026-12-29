import uuid
from typing import Literal
conversations:dict[str,list[dict[str,str]]]={}
MAX_HISTORY_MESSAGES=10
def create_session()->str:
    """Create a new conversation session and return it unique id"""
    session_id=str(uuid.uuid4())
    conversations[session_id]=[]
    return session_id

def add_message(session_id: str, role: Literal["user","assistant"], content: str) -> None:
    """Append a message to an existing conversation session."""
    if session_id not in conversations:
        raise ValueError(f"Session '{session_id}' not found.")

    conversations[session_id].append({"role": role, "content": content})

def get_history(session_id:str)->list[dict[str,str]]:
    """Retrieve the message history for a given conversation session"""
    if session_id not in conversations:
        raise ValueError(f"Session id: {session_id} not found")
    
    return conversations[session_id][-MAX_HISTORY_MESSAGES:].copy()

