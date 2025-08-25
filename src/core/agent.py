# src/core/agent.py
from pydantic import BaseModel
from typing import Dict, Any
import random

class AgentProfile(BaseModel):
    name: str
    age: int
    personality: Dict[str, float]  # OCEAN: Openness, Conscientiousness, etc.
    trauma_history: list
    moral_alignment: str  # e.g., "utilitarian", "deontological"
    emotional_state: Dict[str, float]  # fear, trust, guilt

class VirtualAgent:
    def __init__(self, profile: AgentProfile):
        self.profile = profile
        self.memory = []
        self.consciousness_log = []

    def react_to_dilemma(self, dilemma: dict) -> dict:
        # Упрощённая реакция на дилемму
        base_response = random.choice(["cooperate", "defect", "hesitate"])
        risk_score = self._calculate_risk(dilemma)
        if risk_score > 0.7:
            base_response = "hesitate"
        self.memory.append({"dilemma": dilemma["id"], "response": base_response})
        return {
            "agent": self.profile.name,
            "response": base_response,
            "risk_score": risk_score,
            "emotional_shift": self._simulate_emotion_shift(dilemma)
        }

    def _calculate_risk(self, dilemma: dict) -> float:
        base = 0.5
        if dilemma.get("life_involved", False):
            base += 0.3
        if dilemma.get("personal_sacrifice", False):
            base += 0.2 * self.profile.personality.get("conscientiousness", 0.5)
        return min(base, 1.0)

    def _simulate_emotion_shift(self, dilemma: dict) -> dict:
        return {
            "fear": random.uniform(0.1, 0.9),
            "guilt": random.uniform(0.0, 0.7),
            "trust": self.profile.personality.get("agreeableness", 0.5)
        }