import os
import json
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)
KEY = os.environ.get("GEMINI_API_KEY")

# Automatically provided by Vercel when you link Upstash Redis
REDIS_URL = os.environ.get("KV_REST_API_URL") or os.environ.get("UPSTASH_REDIS_REST_URL")
REDIS_TOKEN = os.environ.get("KV_REST_API_TOKEN") or os.environ.get("UPSTASH_REDIS_REST_TOKEN")

def load_cloud_history():
    if not REDIS_URL or not REDIS_TOKEN:
        return []
    try:
        r = requests.get(
            f"{REDIS_URL}/get/my_ai_chat_history",
            headers={"Authorization": f"Bearer {REDIS_TOKEN}"},
            timeout=5
        )
        res = r.json().get("result")
        return json.loads(res) if res else []
    except Exception:
        return []

def save_cloud_history(history_list):
    if not REDIS_URL or not REDIS_TOKEN:
        return
    try:
        # Strip base64 images before saving to Redis so storage stays fast & compact
        clean_history = [
            {"role": m["role"], "parts": [p for p in m.get("parts", []) if p.get("text")]}
            for m in history_list
        ]
        requests.post(
            f"{REDIS_URL}/set/my_ai_chat_history",
            headers={"Authorization": f"Bearer {REDIS_TOKEN}"},
            data=json.dumps(clean_history),
            timeout=5
        )
    except Exception:
        pass

@app.route("/favicon.ico")
def fav():
    return "", 204

@app.route("/api/history", methods=["GET", "DELETE"])
def history_route():
    if request.method == "DELETE":
        save_cloud_history([])
        return jsonify({"cleared": True})
    return jsonify({"history": load_cloud_history(), "cloud_enabled": bool(REDIS_URL)})

@app.route("/", defaults={"p": ""}, methods=["GET", "POST"])
@app.route("/<path:p>", methods=["GET", "POST"])
def handle(p):
    if request.method == "GET":
        return jsonify({
            "ok": True,
            "has_key": bool(KEY),
            "cloud_history": bool(REDIS_URL)
        })

    if not KEY:
        return jsonify({"error": "Missing GEMINI_API_KEY in Vercel Environment Variables"}), 500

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

    host = "generativelanguage" + ".googleapis.com"
    endpoint = f"https://{host}/v1beta/interactions"
    headers = {
        "x-goog-api-key": KEY,
        "Content-Type": "application/json",
        "Api-Revision": "2026-05-20"
    }

    err_msg = ""
    for mdl in ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]:
        try:
            r = requests.post(endpoint, headers=headers, json={"model": mdl, "store": False, "input": turns}, timeout=25)
            out = r.json()

            if isinstance(out, list):
                out = out[0] if len(out) > 0 and isinstance(out[0], dict) else {"error": str(out)}

            if not isinstance(out, dict):
                err_msg = str(out)
                continue

            if "error" in out:
                e = out["error"]
                err_msg = e.get("message", str(e)) if isinstance(e, dict) else str(e)
                continue

            for st in reversed(out.get("steps", [])):
                if isinstance(st, dict) and st.get("type") == "model_output":
                    for c in st.get("content", []):
                        if isinstance(c, dict) and c.get("type") == "text" and c.get("text"):
                            reply = c["text"]
                            # Save updated conversation to Upstash Redis
                            updated_msgs = msgs + [{"role": "model", "parts": [{"text": reply}]}]
                            save_cloud_history(updated_msgs)
                            return jsonify({"reply": reply})
        except Exception as ex:
            err_msg = str(ex)

    return jsonify({"error": err_msg or "No response from Gemini"}), 503
    
