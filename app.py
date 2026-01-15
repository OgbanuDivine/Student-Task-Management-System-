from flask import Flask, request, jsonify
from task_manager import TaskManager

app = Flask(__name__)
task_manager = TaskManager()

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.json
    task = task_manager.add_task(data["title"], data["description"])
    return jsonify(task.to_dict()), 201

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(task_manager.get_all_tasks())

@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.json
    task = task_manager.update_task(
        task_id,
        data["title"],
        data["description"],
        data["status"]
    )
    if task:
        return jsonify(task.to_dict())
    return jsonify({"error": "Task not found"}), 404

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    success = task_manager.delete_task(task_id)
    if success:
        return jsonify({"message": "Task deleted"})
    return jsonify({"error": "Task not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
