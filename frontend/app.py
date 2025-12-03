from flask import Flask, render_template, request, redirect
import requests
import re

app = Flask(__name__)

BACKEND_URL = "http://backend:5001"


def parse_timestamp(msg):
    match = re.search(r'\(updated at (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\)', msg)
    if match:
        return match.group(1)
    return None


@app.route("/", methods=["GET"])
def index():
    try:
        resp = requests.get(f"{BACKEND_URL}/api/message")
        data = resp.json()
        msg = data.get("message", "")
    except:
        msg = ""

    timestamp = parse_timestamp(msg)
    return render_template("index.html", current_message=msg, last_updated=timestamp)


@app.route("/update", methods=["POST"])
def update():
    new_msg = request.form.get("new_message", "")
    requests.post(f"{BACKEND_URL}/api/message", json={"message": new_msg})
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
