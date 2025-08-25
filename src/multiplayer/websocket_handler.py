# src/multiplayer/websocket_handler.py
from flask_socketio import emit

def register_socket_events(socketio):
    @socketio.on('join_session')
    def on_join(data):
        session_id = data['session_id']
        emit('status', {'msg': f'Присоединились к сессии {session_id}'}, room=session_id)

    @socketio.on('agent_decision')
    def on_decision(data):
        emit('decision_made', data, broadcast=True)