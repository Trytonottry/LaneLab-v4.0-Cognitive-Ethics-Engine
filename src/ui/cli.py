# src/ui/cli.py
def run_cli(agent, dilemma_engine, ethics_monitor):
    while True:
        cmd = input("\n[Лейн] > ").strip().lower()
        if cmd == "run experiment":
            dilemma = dilemma_engine.generate_scenario()
            print(f"🎯 Дилемма: {dilemma['title']}")
            print(dilemma['description'])
            response = agent.react_to_dilemma(dilemma)
            print(f"🧠 Реакция агента: {response['response']}")

            harm = ethics_monitor.evaluate_harm(dilemma.get("harm_score", 0.5))
            print(f"⚖️  Этическая оценка: {harm['level']} — {harm['message']}")

        elif cmd == "exit":
            print("🔚 Эксперимент завершён. Вы не будете тем же.")
            break
        else:
            print("Доступные команды: run experiment, exit")