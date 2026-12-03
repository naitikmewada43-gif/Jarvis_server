  from flask import Flask, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "Jarvis is running"})

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(force=True)
        question = data.get("message", "").strip()

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": "You are Jarvis. Speak naturally in Hindi or Hinglish."},
                {"role": "user", "content": question}
            ]
        )

        return jsonify({"reply": response.choices[0].message.content})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
