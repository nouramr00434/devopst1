import logging, os
from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("task-api")
tasks = [{"id": 1, "title": "Learn Docker basics", "completed": False}]
next_id = 2

@app.get("/")
def home():
    return jsonify(service="Task API", status="running", endpoints=["/health", "/api/tasks"])

@app.get("/health")
def health():
    return jsonify(status="healthy", timestamp=datetime.now(timezone.utc).isoformat()), 200

@app.get("/api/tasks")
def list_tasks():
    return jsonify(tasks=tasks, count=len(tasks))

@app.post("/api/tasks")
def create_task():
    global next_id
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify(error="A non-empty 'title' is required"), 400
    item = {"id": next_id, "title": title.strip(), "completed": False}
    next_id += 1
    tasks.append(item)
    log.info("Created task id=%s", item["id"])
    return jsonify(item), 201

@app.patch("/api/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    if not isinstance(data.get("completed"), bool):
        return jsonify(error="'completed' must be a boolean"), 400
    for item in tasks:
        if item["id"] == task_id:
            item["completed"] = data["completed"]
            return jsonify(item)
    return jsonify(error="Task not found"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
