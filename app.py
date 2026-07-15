import os
from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json() or {}
    document_text = data.get("document", "")
    question = data.get("question", "")
    prompt = "Documento:\n" + document_text + "\n\nPregunta: " + question
    response = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}])
    answer = response.choices[0].message.content

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
