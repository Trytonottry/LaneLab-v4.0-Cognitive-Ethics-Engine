# src/ai/llm_interface.py
from transformers import pipeline
import json

class LLMInterface:
    def __init__(self, model_name="sberbank-ai/rugpt3small_based_on_gpt2"):
        self.generator = pipeline("text-generation", model=model_name)

    def generate_dilemma(self, theme: str = "ethics") -> dict:
        prompt = f"Создай этическую дилемму на тему {theme}. Формат JSON: {{" \
                 f'"title": "...", "description": "...", "options": ["...", "..."], "harm_score": 0.0}}'

        result = self.generator(prompt, max_length=300, num_return_sequences=1)
        text = result[0]['generated_text']

        try:
            # Извлечение JSON (упрощённо)
            start = text.find('{')
            end = text.rfind('}') + 1
            return json.loads(text[start:end])
        except:
            return {
                "title": "Ошибка генерации",
                "description": "LLM не смог сформировать валидный JSON.",
                "harm_score": 0.5
            }