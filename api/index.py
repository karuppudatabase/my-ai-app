import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

api_key = os.environ.get("GEMINI_API_KEY")

@app.route("/favicon.ico")
def favicon():
    return "", 204

@app.route("/", defaults={"path": ""}, methods=["GET", "POST"])
@app.route("/<path:path>", methods=["GET", "POST"])
def catch_all(path):
    if request.method == "GET":
        return jsonify({
            "status": "Fast Gemini backend is running!",
            "key_loaded": bool(api_key),
            "key_prefix": api_key[:6] if api_key else None
        })

    if not api_key:
        return jsonify({"error": "GEMINI_API_KEY is missing in Vercel Environment Variables."}), 500

    data = request.get_json() or {}
    history = data.get("history", [])
    if not history:
        return jsonify({"error": "Empty message history received."}), 400

    # Complete Gemini REST API URL built safely
    base = "https://googleapis.com"
    endpoint = "/v1beta/models/gemini-2.5-flash:generateContent?key="
    full_url = base + endpoint + api_key

    try:
        res = requests.post(
            full_url,
            headers={"Content-Type": "application/json"},
            json={"contents": history},
            timeout=15
        )
        result = res.json()

        if "error" in result:
            return jsonify({"error": result["error"].get("message", "Gemini API Error")}), 400

        reply = result["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
