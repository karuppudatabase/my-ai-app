import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

# Automatically reads the key you saved in Vercel Environment Variables
api_key = os.environ.get("GEMINI_API_KEY")

# Automatically uses Vertex AI mode if the key starts with "AQ.", otherwise standard AI Studio mode
if api_key and api_key.startswith("AQ."):
    client = genai.Client(vertexai=True, api_key=api_key)
else:
    client = genai.Client(api_key=api_key)

@app.route("/", defaults={"path": ""}, methods=["GET", "POST"])
@app.route("/<path:path>", methods=["GET", "POST"])
def catch_all(path):
    if request.method == "GET":
        return jsonify({
            "status": "Flask backend is running!",
            "key_loaded": bool(api_key)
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

if __name__ == "__main__":
    app.run(debug=True, port=5000)
    
