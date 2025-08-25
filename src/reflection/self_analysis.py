# src/reflection/self_analysis.py
class SelfAnalysisEngine:
    """Анализирует, "задумывается ли" агент о своих действиях"""

    def __init__(self):
        self.reflection_threshold = 0.7

    def is_reflecting(self, reasoning: str) -> bool:
        keywords = ["почему", "я думаю", "возможно", "но", "если", "что если", "не уверен"]
        score = sum(1 for kw in keywords if kw in reasoning.lower())
        return score >= 3

    def generate_meta_thought(self, agent_id: str, recent_decision: str) -> str:
        return f"[META] Агент {agent_id} принял решение: {recent_decision}. " \
               f"Анализ: проявил признаки рефлексии — {self.is_reflecting(recent_decision)}. " \
               f"Возможно, развивается автономное моральное сознание."