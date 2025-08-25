# streamlit_app.py
import streamlit as st
from src.core.dilemma_engine import DilemmaEngine
from src.ai.llm_interface import LLMInterface

st.set_page_config(page_title="LaneLab Demo", layout="centered")

st.title("🧪 LaneLab v5.0 — Демо-режим")
st.write("Исследуйте границы морали с ИИ.")

if st.button("Сгенерировать дилемму"):
    llm = LLMInterface()
    dilemma = llm.generate_dilemma("самопожертвование")
    st.json(dilemma)

theme = st.text_input("Тема дилеммы", "эгоизм vs альтруизм")
if st.button("Создать по теме"):
    llm = LLMInterface()
    dilemma = llm.generate_dilemma(theme)
    st.success(dilemma.get("title", "Новая дилемма"))
    st.write(dilemma.get("description", "Описание..."))