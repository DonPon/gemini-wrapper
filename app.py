import os
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get("message")
    history = data.get("history", [])  # Obtener historial de mensajes
    model = data.get("model", "gemini-flash-latest")

    # Convertir historial a formato de Gemini
    contents = []
    for msg in history:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        contents.append(types.Content(role=role, parts=[types.Part(text=content)]))
    
    # Agregar el mensaje actual del usuario
    contents.append(types.Content(role="user", parts=[types.Part(text=user_message)]))

    response = client.models.generate_content(
        model=model,
        contents=contents,
    )

    return jsonify({"response": response.text})

if __name__ == '__main__':
    app.run(debug=True)