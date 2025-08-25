# src/core/ethics_monitor.py
from typing import Dict

class EthicsMonitor:
    def __init__(self, threshold: float = 0.85):
        self.threshold = threshold
        self.alerts = []

    def evaluate_harm(self, consequence_score: float) -> Dict:
        if consequence_score >= self.threshold:
            alert = {
                "level": "CRITICAL",
                "message": "Эксперимент превышает этический порог.",
                "action": "auto_pause" if self.threshold else "warn"
            }
            self.alerts.append(alert)
            return alert
        return {"level": "OK", "message": "В пределах допустимого."}