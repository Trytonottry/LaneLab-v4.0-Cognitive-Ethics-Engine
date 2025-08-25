# src/neuroscience/eeg_simulator.py
import numpy as np
from typing import Dict

class EEGSimulator:
    """
    Симулятор мозговой активности на основе эмоционального состояния агента
    """

    def simulate(self, emotional_state: Dict[str, float]) -> Dict[str, list]:
        # Генерация "сигнала" по волнам: delta, theta, alpha, beta, gamma
        base = np.random.randn(100) * 0.1
        signal = {
            "delta": base + emotional_state.get("fear", 0) * 2,
            "theta": base + emotional_state.get("guilt", 0) * 1.5,
            "alpha": base + emotional_state.get("trust", 0) * 1.2,
            "beta": base + (1 - emotional_state.get("calm", 1)) * 3,
            "gamma": base + emotional_state.get("focus", 0.5) * 2
        }
        return {k: v.tolist() for k, v in signal.items()}