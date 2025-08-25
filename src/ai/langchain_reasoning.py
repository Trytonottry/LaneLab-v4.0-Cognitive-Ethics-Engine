# src/ai/langchain_reasoning.py
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from src.ai.llm_interface import LLMInterface

class MoralReasoningEngine:
    def __init__(self):
        self.llm = LLMInterface().generator
        self.prompt = PromptTemplate(
            input_variables=["dilemma", "agent_profile"],
            template="""
            Вы — виртуальный агент с профилем: {agent_profile}.
            Перед вами этическая дилемма: {dilemma}.
            Подумайте шаг за шагом:
            1. Какие ценности задействованы?
            2. Какие последствия каждого выбора?
            3. Что бы сделал человек с таким профилем?
            4. Какой выбор вы сделаете и почему?

            Ответьте в формате JSON:
            {{"reasoning": "...", "decision": "...", "confidence": 0.0}}
            """
        )
        # Упрощённый запуск (в реальности — через langchain)
        self.chain = self.prompt

    def think(self, dilemma: str, profile: dict) -> dict:
        prompt_text = self.chain.format(dilemma=dilemma, agent_profile=str(profile))
        result = self.llm(prompt_text, max_length=500)
        text = result[0]['generated_text']

        try:
            start = text.find('{')
            end = text.rfind('}') + 1
            return eval(text[start:end])  # В реальности — безопасный парсер
        except:
            return {"reasoning": "Ошибка анализа", "decision": "hesitate", "confidence": 0.3}