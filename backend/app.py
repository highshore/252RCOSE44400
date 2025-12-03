from flask import Flask, request, jsonify
import os
from datetime import datetime

app = Flask(__name__)

DATA_PATH = "/data/message.txt"


def read_message():
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            return f.read()
    return ""


def write_message(msg):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"{msg} (updated at {timestamp})"
    with open(DATA_PATH, "w") as f:
        f.write(formatted)


@app.route("/api/message", methods=["GET"])
def get_message():
    msg = read_message()
    return jsonify({"message": msg})


@app.route("/api/message", methods=["POST"])
def update_message():
    data = request.get_json()
    msg = data.get("message", "")
    write_message(msg)
    return jsonify({"status": "ok"})


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
