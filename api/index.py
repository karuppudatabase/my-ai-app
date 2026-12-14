import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

# Paste your API key directly inside the quotes

GEMINI_API_KEY = "AQ.Ab8RN6Ln6_evo4-y8rz1SQq6Fyx_bGnB3oRZtJ5DRyHsiV8JoQ"
client = genai.Client(api_key=GEMINI_API_KEY)

@app.route("/api/chat", methods=["POST"])
@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        history = data.get("history", [])
        
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=history
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
        # Optional: Only runs when you test locally on your PC (ignored by Vercel)
if __name__ == "__main__":
    app.run(debug=True, port=5000)
