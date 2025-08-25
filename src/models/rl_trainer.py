# src/models/rl_trainer.py
import numpy as np
from sklearn.linear_model import SGDRegressor

class RLTrainer:
    def __init__(self):
        self.model = SGDRegressor()
        self.fitted = False

    def train_step(self, state: np.ndarray, reward: float):
        state = state.reshape(1, -1)
        if not self.fitted:
            self.model.partial_fit(state, [reward])
            self.fitted = True
        else:
            self.model.partial_fit(state, [reward])

    def predict_value(self, state: np.ndarray) -> float:
        return self.model.predict(state.reshape(1, -1))[0]