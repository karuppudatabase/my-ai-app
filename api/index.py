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
            "status": "Gemini Interactions backend is running!",
            "key_loaded": bool(api_key),
            "key_prefix": api_key[:6] if api_key else None
        })

    if not api_key:
        return jsonify({"error": "GEMINI_API_KEY is missing in Vercel Environment Variables."}), 500

    data = request.get_json() or {}
    history = data.get("history", [])
    if not history:
        return jsonify({"error": "Empty message history received."}), 400

    # Convert chat history to Interactions API format
    formatted_input = []
    for msg in history:
        text = msg.get("parts", [{}])[0].get("text", "")
        if not text:
            continue
        if msg.get("role") == "model":
            formatted_input.append({
                "type": "model_output",
                "content": [{"type": "text", "text": text}]
            })
        else:
            formatted_input.append({
                "type": "user_input",
                "content": [{"type": "text", "text": text}]
            })

    host = "generativelanguage" + ".googleapis.com"
    full_url = f"https://{host}/v1beta/interactions"

    try:
        res = requests.post(
            full_url,
            headers={
                "x-goog-api-key": api_key,
                "Content-Type": "application/json",
                "Api-Revision": "2026-05-20"
            },
            json={
                "model": "gemini-3.5-flash-lite",
                "store": False,
                "input": formatted_input
            },
            timeout=15
        )

        result = res.json()

        if "error" in result:
            err_msg = result["error"].get("message", str(result["error"])) if isinstance(result["error"], dict) else str(result["error"])
            return jsonify({"error": err_msg}), 400

        # Extract the reply text from the completed interaction steps
        reply_text = ""
        for step in reversed(result.get("steps", [])):
            if step.get("type") == "model_output":
                for block in step.get("content", []):
                    if block.get("type") == "text":
                        reply_text = block.get("text", "")
                        break
                if reply_text:
                    break

        return jsonify({"reply": reply_text or "No text returned."})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
