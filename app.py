from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key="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")

@app.route("/")
def home():
    return "Flask-приложение с ChatGPT работает! 🚀"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_message = data.get("message", "")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Ты помощник, отвечай кратко."},
            {"role": "user", "content": user_message}
        ]
    )
    answer = response.choices[0].message.content
    return jsonify({"reply": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
