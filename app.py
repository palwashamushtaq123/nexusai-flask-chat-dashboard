import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

DEFAULT_MODEL = "openai/gpt-oss-20b"


def get_groq_api_key():
    return (
        os.environ.get("GROQ_API_KEY")
        or os.environ.get("GROQ_API_KEY_1")
        or os.environ.get("GROQ_API_KEY_2")
    )


def generate_response(messages):
    api_key = get_groq_api_key()
    if not api_key:
        raise ValueError("Missing GROQ_API_KEY in environment variables.")

    model_name = os.environ.get("GROQ_MODEL") or DEFAULT_MODEL
    client = Groq(api_key=api_key)

    completion = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            *messages
        ]
    )

    return completion.choices[0].message.content


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    messages = data.get("messages")

    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "Messages are required"}), 400

    if len(messages) > 20:
        return jsonify({"error": "Too many messages"}), 400

    for message in messages:
        if (
            not isinstance(message, dict)
            or message.get("role") not in ("user", "assistant")
            or not isinstance(message.get("content"), str)
            or not message["content"].strip()
        ):
            return jsonify({"error": "Invalid message"}), 400

    try:
        answer = generate_response(messages)
        return jsonify({"response": answer})
    except ValueError as exc:
        app.logger.error("Configuration error: %s", exc)
        return jsonify({"error": str(exc)}), 500
    except Exception:
        app.logger.exception("Groq API error")
        return jsonify({"error": "Unable to generate response"}), 502


if __name__ == "__main__":
    app.run(debug=True)