# session_memory.py
import uuid
from datetime import datetime, timedelta

# Added a timestamp to sessions for potential cleanup
sessions = {}

def create_session():
    session_id = str(uuid.uuid4())
    sessions[session_id] = {
        "history": [],
        "clarifications": {},
        "created_at": datetime.now() # Added for tracking
    }
    return session_id

def get_session(session_id: str):
    if session_id not in sessions:
        sessions[session_id] = {
            "history": [],
            "clarifications": {},
            "created_at": datetime.now()
        }
    return sessions[session_id]

def update_history(session_id: str, role: str, content: str):
    session = get_session(session_id)
    session["history"].append({"role": role, "content": content})