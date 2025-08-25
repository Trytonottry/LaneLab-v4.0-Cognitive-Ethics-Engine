# src/core/dilemma_engine.py
import json
import os
from typing import List, Dict

class DilemmaEngine:
    def __init__(self, dilemma_dir: str = "data/dilemmas"):
        self.dilemma_dir = dilemma_dir
        self.dilemmas = self._load_dilemmas()

    def _load_dilemmas(self) -> List[Dict]:
        dilemmas = []
        for file in os.listdir(self.dilemma_dir):
            if file.endswith(".json"):
                with open(os.path.join(self.dilemma_dir, file), "r", encoding="utf-8") as f:
                    dilemmas.append(json.load(f))
        return dilemmas

    def generate_scenario(self) -> Dict:
        return random.choice(self.dilemmas)