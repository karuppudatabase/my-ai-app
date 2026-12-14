import os
from flask import Flask, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

# Reads your AIzaSy... key safely from Vercel Environment Variables
api_key = os.environ.get("GEMINI_API_KEY")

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
            "status": "Gemini backend is running!",
            "key_loaded": bool(api_key),
            "key_prefix": api_key[:6] if api_key else None
        })

    data = request.get_json() or {}
    history = data.get("history", [])
    if not history:
        return jsonify({"error": "Empty message history received."}), 400

    # Tries active free Gemini Flash models in order
    models_to_try = ["gemini-2.5-flash", "gemini-2.5-flash-lite"]
    last_error = ""

    for model_name in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=history
            )
            return jsonify({
                "reply": response.text,
                "model_used": model_name
            })
        except Exception as e:
            last_error = f"[{model_name}] {str(e)}"

    return jsonify({"error": last_error}), 500
    
