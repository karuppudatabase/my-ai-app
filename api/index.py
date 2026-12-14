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
            "status": "Pro Gemini backend is running!",
            "key_loaded": bool(api_key),
            "key_prefix": api_key[:6] if api_key else None
        })

    if not api_key:
        return jsonify({"error": "GEMINI_API_KEY is missing in Vercel Environment Variables."}), 500

    data = request.get_json() or {}
    history = data.get("history", [])
    system_prompt = data.get("system_prompt", "You are a helpful, friendly AI assistant.")

    if not history:
        return jsonify({"error": "Empty message history received."}), 400

    # Build Interactions API input array (supports text + base64 images)
    formatted_input = []
    for idx, msg in enumerate(history):
        parts = msg.get("parts", [])
        if not parts:
            continue

        if msg.get("role") == "model":
            text = parts[0].get("text", "")
            if text:
                formatted_input.append({
                    "type": "model_output",
                    "content": [{"type": "text", "text": text}]
                })
        else:
            content_blocks = []
            # Prepend custom personality instruction on the first user message
            if idx == 0 and system_prompt:
                content_blocks.append({"type": "text", "text": f"[System Instruction: {system_prompt}]\n\n"})

            for part in parts:
                if "text" in part and part["text"]:
                    content_blocks.append({"type": "text", "text": part["text"]})
                elif "image_data" in part and part["image_data"]:
                    content_blocks.append({
                        "type": "image",
                        "data": part["image_data"],
                        "mime_type": part.get("mime_type", "image/jpeg")
                    })

            if content_blocks:
                formatted_input.append({
                    "type": "user_input",
                    "content": content_blocks
                })

    host = "generativelanguage" + ".googleapis.com"
    full_url = f"https://{host}/v1beta/interactions"

    models_to_try = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]
    last_error = ""

    for model_name in models_to_try:
        try:
            res = requests.post(
                full_url,
                headers={
                    "x-goog-api-key": api_key,
                    "Content-Type": "application/json",
                    "Api-Revision": "2026-05-20"
                },
                json={
                    "model": model_name,
                    "store": False,
                    "input": formatted_input
                },
                timeout=20
            )

            result = res.json()

            if "error" in result:
                err = result["error"]
                last_error = err.get("message", str(err)) if isinstance(err, dict) else str(err)
                continue

            reply_text = ""
            for step in reversed(result.get("steps", [])):
                if step.get("type") == "model_output":
                    for block in step.get("content", []):
                        if block.get("type") == "text":
                            reply_text = block.get("text", "")
                            break
                    if reply_text:
                        break

            if reply_text:
                return jsonify({"reply": reply_text, "model_used": model_name})
        except Exception as e:
            last_error = str(e)

    return jsonify({"error": last_error}), 503
    
