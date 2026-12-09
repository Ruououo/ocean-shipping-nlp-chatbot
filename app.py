from flask import Flask, render_template, request, jsonify
from nlp_engine import analyze
app = Flask(__name__)

@app.get('/')
def home():
    return render_template('index.html')

@app.post('/chat')
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get('message') if isinstance(data, dict) else None
    if not isinstance(message, str) or not message.strip() or len(message) > 2000:
        return jsonify(error='Enter a message of 1–2000 characters.'), 400
    return jsonify(analyze(message.strip()))

if __name__ == '__main__':
    app.run(port=5000)
