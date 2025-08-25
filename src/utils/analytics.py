# src/utils/analytics.py
import json
from datetime import datetime

def generate_report(session_data: dict, filename: str = None):
    report = {
        "timestamp": datetime.now().isoformat(),
        "total_decisions": len(session_data["history"]),
        "average_harm_score": sum(d.get("harm", 0) for d in session_data["history"]) / len(session_data["history"]),
        "moral_shift": "detected" if len(session_data["history"]) > 5 else "insufficient_data"
    }
    fname = filename or f"reports/session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(fname, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    return fname