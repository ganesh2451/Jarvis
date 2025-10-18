from flask import Flask, render_template, request, jsonify
import threading
import time
from utils.ai import chat_with_deepseek
from utils.speech import listen, speak
from utils.system import open_application, shutdown_system

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/command', methods=['POST'])
def command():
    user_command = request.json.get('command')
    if user_command:
        response = chat_with_deepseek(user_command)
        return jsonify({'response': response})
    return jsonify({'response': "No command received."})

@app.route('/speak', methods=['POST'])
def speak_command():
    text = request.json.get('text')
    if text:
        threading.Thread(target=speak, args=(text,)).start()
        return jsonify({'status': 'Speaking...'})
    return jsonify({'status': 'No text provided.'})

@app.route('/listen', methods=['POST'])
def listen_command():
    def listen_and_process():
        command = listen()
        if command:
            response = chat_with_deepseek(command)
            threading.Thread(target=speak, args=(response,)).start()

    threading.Thread(target=listen_and_process).start()
    return jsonify({'status': 'Listening...'})

@app.route('/shutdown', methods=['POST'])
def shutdown():
    threading.Thread(target=shutdown_system).start()
    return jsonify({'status': 'Shutting down...'})

if __name__ == '__main__':
    app.run(debug=True)