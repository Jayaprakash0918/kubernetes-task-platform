from flask import Flask, jsonify, request
from uuid import uuid4
from datetime import datetime, timezone

app = Flask(__name__)

# Temporary in-memory storage.
tasks = []


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "Task Management API",
        "status": "running",
        "version": "0.2"
    })


@app.route("/healthz", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks), 200


@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "A valid title is required"}), 400

    task = {
        "id": str(uuid4()),
        "title": title.strip(),
        "description": data.get("description", ""),
        "completed": False,
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    tasks.append(task)

    return jsonify(task), 201