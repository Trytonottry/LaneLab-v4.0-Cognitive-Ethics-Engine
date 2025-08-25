# src/ui/dashboard.py
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def visualize_consequence_tree(decisions: list):
    fig = make_subplots(rows=1, cols=1)
    fig.add_trace(go.Scatter(x=list(range(len(decisions))), y=[d['score'] for d in decisions],
                             mode='lines+markers', name='Моральный вес'))
    fig.update_layout(title="Цепочка последствий", xaxis_title="Решение", yaxis_title="Этический вес")
    fig.show()