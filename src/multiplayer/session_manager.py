# src/multiplayer/session_manager.py
class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create_session(self, session_id: str, agents: list):
        self.sessions[session_id] = {
            "agents": agents,
            "history": [],
            "active": True
        }

    def add_decision(self, session_id: str, decision: dict):
        if session_id in self.sessions:
            self.sessions[session_id]["history"].append(decision)

    def get_state(self, session_id: str):
        return self.sessions.get(session_id, None)