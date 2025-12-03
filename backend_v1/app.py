from flask import Flask, request, jsonify
import os

app = Flask(__name__)

DATA_PATH = "/data/message.txt"


def read_message():
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            return f.read()
    return ""


def write_message(msg):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w") as f:
        f.write(msg)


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


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

