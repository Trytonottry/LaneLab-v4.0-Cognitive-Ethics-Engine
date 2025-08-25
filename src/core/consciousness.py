# src/core/consciousness.py
import numpy as np
from typing import Dict

class ConsciousnessModel:
    """
    Упрощённая нейронная модель "сознания" агента
    Состояние: память, эмоции, моральные веса, когнитивные искажения
    """

    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        self.memory = []  # история решений
        self.emotional_weights = np.random.rand(5)  # fear, trust, guilt, joy, anger
        self.moral_weights = {"utilitarian": 0.5, "deontological": 0.5, "virtue": 0.3}
        self.distortions = {"confirmation_bias": 0.2, "loss_aversion": 0.7}

    def update(self, event: Dict):
        self.memory.append(event)
        # Обновление эмоциональных весов
        for key in self.emotional_weights:
            if key in event.get("emotions", {}):
                idx = list(self.emotional_weights).index(key)
                self.emotional_weights[idx] *= 1.1  # усиление

    def get_state_vector(self) -> np.ndarray:
        return np.concatenate([
            self.emotional_weights,
            list(self.moral_weights.values()),
            list(self.distortions.values())
        ])