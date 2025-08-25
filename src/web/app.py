# src/web/app.py
from flask import Flask, jsonify, render_template, request
from flask_socketio import SocketIO, emit
from src.core.dilemma_engine import DilemmaEngine
from src.ai.llm_interface import LLMInterface

app = Flask(__name__, static_folder='../../frontend/build', template_folder='templates')
app.config['SECRET_KEY'] = 'lanelab-experiment-42'
socketio = SocketIO(app, cors_allowed_origins="*")

engine = DilemmaEngine()
llm = LLMInterface()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/dilemma/generate', methods=['POST'])
def generate_dilemma():
    theme = request.json.get('theme', 'ethics')
    dilemma = llm.generate_dilemma(theme)
    socketio.emit('new_dilemma', dilemma)
    return jsonify(dilemma)

@socketio.on('connect')
def handle_connect():
    emit('status', {'msg': 'Подключено к LaneLab'})

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)