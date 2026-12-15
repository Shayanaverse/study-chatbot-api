from flask import Flask, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)
client = genai.Client()  # reads GEMINI_API_KEY from your environment
MODEL = "gemini-3.5-flash-lite"

SYSTEM = (
    "You are StudyBuddy, a friendly study helper for college students. "
    "Explain topics in simple words with one short example. "
    "Keep answers under 150 words."
)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or not data.get("message"):
        return jsonify({"error": "message is required"}), 400
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=data["message"],
            config=types.GenerateContentConfig(system_instruction=SYSTEM),
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": "AI request failed", "details": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)