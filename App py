from flask import Flask, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

conversation_history = [
    {
        "role": "system",
        "content": "You are Jarvis, a smart AI assistant. Speak naturally in Hindi or Hinglish. Remember the conversation context and answer accordingly."
    }
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "Jarvis is running"})

@app.route("/chat", methods=["POST"])
def chat():
    global conversation_history

    try:
        data = request.get_json(force=True)
        question = data.get("message", "").strip()

        if not question:
            return jsonify({"error": "Message is empty"}), 400

        conversation_history.append({
            "role": "user",
            "content": question
        })

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=conversation_history
        )

        answer = response.choices[0].message.content

        conversation_history.append({
            "role": "assistant",
            "content": answer
        })

        if len(conversation_history) > 21:
            conversation_history = [
                conversation_history[0]
            ] + conversation_history[-20:]

        return jsonify({"reply": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
