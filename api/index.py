import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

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
        
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=history
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
