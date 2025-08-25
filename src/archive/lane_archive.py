# src/archive/lane_archive.py
import json
import os
from datetime import datetime

class LaneArchive:
    def __init__(self, archive_dir="data/archive"):
        self.archive_dir = archive_dir
        os.makedirs(archive_dir, exist_ok=True)

    def save_experiment(self, experiment_data: dict):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = os.path.join(self.archive_dir, f"exp_{timestamp}.json")
        experiment_data["archived_at"] = datetime.now().isoformat()
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(experiment_data, f, ensure_ascii=False, indent=2)
        return filename

    def search(self, query: str) -> list:
        results = []
        for file in os.listdir(self.archive_dir):
            if file.endswith(".json"):
                with open(os.path.join(self.archive_dir, file), 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if query.lower() in json.dumps(data).lower():
                        results.append(data)
        return results