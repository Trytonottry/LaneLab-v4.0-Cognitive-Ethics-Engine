# main.py
from src.core.agent import VirtualAgent, AgentProfile
from src.core.dilemma_engine import DilemmaEngine
from src.core.ethics_monitor import EthicsMonitor
from src.ui.cli import run_cli
import yaml

if __name__ == "__main__":
    with open("config.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    print("🧪 Запуск LaneLab v3.2...")
    print("⚠️  Внимание: использование может вызвать экзистенциальный кризис.")

    monitor = EthicsMonitor(threshold=config['ethics']['threshold'])
    engine = DilemmaEngine()

    # Пример агента
    profile = AgentProfile(
        name="John",
        age=34,
        personality={"openness": 0.8, "conscientiousness": 0.6, "extraversion": 0.4},
        trauma_history=["loss", "betrayal"],
        moral_alignment="utilitarian",
        emotional_state={"fear": 0.3, "trust": 0.7}
    )
    agent = VirtualAgent(profile)

    # Запуск CLI
    run_cli(agent, engine, monitor)