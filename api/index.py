import os
from flask import Flask, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

api_key = os.environ.get("GEMINI_API_KEY")

# 8-second timeout so Vercel never hangs indefinitely
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=8000)
)

@app.route("/favicon.ico")
def favicon():
    return "", 204

@app.route("/", defaults={"path": ""}, methods=["GET", "POST"])
@app.route("/<path:path>", methods=["GET", "POST"])
def catch_all(path):
    if request.method == "GET":
        return jsonify({
            "status": "Flask backend is running!",
            "key_loaded": bool(api_key),
            "key_prefix": api_key[:6] if api_key else None
        })

    try:
        data = request.get_json() or {}
        history = data.get("history", [])
        if not history:
            return jsonify({"error": "Empty message history received."}), 400

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=history
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
