import os
import sys

from flask import Flask, jsonify, request, send_from_directory

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from ai.model import analyze

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(os.path.join(ROOT, "frontend"), "index.html")


@app.route("/ui/<path:filename>")
def ui(filename):
    return send_from_directory(os.path.join(ROOT, "ui"), filename)


@app.route("/api/analyze", methods=["POST"])
def analyze_route():
    data = request.get_json(silent=True) or {}
    return jsonify({"mood": analyze(data.get("text", ""))})


if __name__ == "__main__":
    app.run(port=8000, debug=True)