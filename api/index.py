import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)
KEY = os.environ.get("GEMINI_API_KEY")

@app.route("/favicon.ico")
def fav():
    return "", 204

@app.route("/", defaults={"p": ""}, methods=["GET", "POST"])
@app.route("/<path:p>", methods=["GET", "POST"])
def handle(p):
    if request.method == "GET":
        return jsonify({"ok": True, "has_key": bool(KEY)})

    if not KEY:
        return jsonify({"error": "Missing GEMINI_API_KEY"}), 500

    body = request.get_json() or {}
    msgs = body.get("history", [])
    role_note = body.get("system_prompt", "")

    turns = []
    for i, m in enumerate(msgs):
        items = m.get("parts", [])
        if m.get("role") == "model":
            txt = items[0].get("text", "") if items else ""
            if txt:
                turns.append({"type": "model_output", "content": [{"type": "text", "text": txt}]})
        else:
            blocks = []
            if i == 0 and role_note:
                blocks.append({"type": "text", "text": f"Role: {role_note}\n"})
            for item in items:
                if item.get("text"):
                    blocks.append({"type": "text", "text": item["text"]})
                elif item.get("image_data"):
                    blocks.append({
                        "type": "image",
                        "data": item["image_data"],
                        "mime_type": item.get("mime_type", "image/jpeg")
                    })
            if blocks:
                turns.append({"type": "user_input", "content": blocks})

    endpoint = "https://generativelanguage" + "about:sanitized"
    headers = {
        "x-goog-api-key": KEY,
        "Content-Type": "application/json",
        "Api-Revision": "2026-05-20"
    }

    err_msg = ""
    for mdl in ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]:
        try:
            r = requests.post(endpoint, headers=headers, json={"model": mdl, "store": False, "input": turns}, timeout=20)
            out = r.json()
            if "error" in out:
                e = out["error"]
                err_msg = e.get("message", str(e)) if isinstance(e, dict) else str(e)
                continue
            for st in reversed(out.get("steps", [])):
                if st.get("type") == "model_output":
                    for c in st.get("content", []):
                        if c.get("type") == "text" and c.get("text"):
                            return jsonify({"reply": c["text"]})
        except Exception as ex:
            err_msg = str(ex)

    return jsonify({"error": err_msg}), 503
    
