import os
from flask import Flask, request, jsonify
from groq import Groq

app = Flask(__name__)

api_key = os.environ.get("GROQ_API_KEY") or os.environ.get("GEMINI_API_KEY")
client = Groq(api_key=api_key, timeout=8.0)

@app.route("/favicon.ico")
def favicon():
    return "", 204

@app.route("/", defaults={"path": ""}, methods=["GET", "POST"])
@app.route("/<path:path>", methods=["GET", "POST"])
def catch_all(path):
    if request.method == "GET":
        return jsonify({
            "status": "Groq backend is running!",
            "key_loaded": bool(api_key),
            "key_prefix": api_key[:4] if api_key else None
        })

    data = request.get_json() or {}
    raw_history = data.get("history", [])
    if not raw_history:
        return jsonify({"error": "Empty message history received."}), 400

    messages = [
        {"role": "system", "content": "You are a helpful, friendly AI assistant."}
    ]
    for msg in raw_history:
        role = "assistant" if msg.get("role") == "model" else "user"
        text = msg.get("parts", [{}])[0].get("text", "")
        if text:
            messages.append({"role": role, "content": text})

    # Active free-tier models on Groq
    models_to_try = ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]
    last_error = ""

    for model_name in models_to_try:
        try:
            completion = client.chat.completions.create(
                model=model_name,
                messages=messages
            )
            return jsonify({
                "reply": completion.choices[0].message.content,
                "model_used": model_name
            })
        except Exception as e:
            last_error = f"[{model_name}] {str(e)}"

    return jsonify({"error": last_error}), 500
