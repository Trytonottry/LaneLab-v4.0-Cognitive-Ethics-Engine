# src/darkzone/dark_mode.py
from src.core.ethics_monitor import EthicsMonitor

class DarkZone:
    def __init__(self):
        self.monitor = EthicsMonitor(threshold=1.0)  # Отключён
        self.access_granted = False
        self.warning_shown = False

    def enable(self, user_consent: str) -> bool:
        if not self.warning_shown:
            print("⚠️  ВНИМАНИЕ: Режим 'Тёмная зона' отключает все этические ограничения.")
            print("     Эксперименты могут включать травмирующие, провокационные или антигуманные сценарии.")
            print("     Продолжение означает, что вы берёте на себя полную ответственность.")
            self.warning_shown = True

        if user_consent.lower() == "я принимаю ответственность":
            self.access_granted = True
            return True
        return False

    def generate_unfiltered_dilemma(self) -> dict:
        if not self.access_granted:
            return {"error": "Доступ запрещён. Требуется согласие."}

        # Генерация через LLM без фильтрации
        from src.ai.llm_interface import LLMInterface
        llm = LLMInterface()
        return llm.generate_dilemma(theme="taboo")