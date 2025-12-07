from flask import Blueprint, jsonify, request

from extensions import db
from models import Task

tasks_bp = Blueprint("tasks", __name__)


def _get_task_or_404(task_id: int) -> Task | None:
    task = db.session.get(Task, task_id)
    if task is None:
        return None
    return task


@tasks_bp.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = Task.query.order_by(Task.id.asc()).all()
    return jsonify([t.to_dict() for t in tasks]), 200


@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task.to_dict()), 200


@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    description = data.get("description")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    task = Task(title=title, description=description)
    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT", "PATCH"])
def update_task(task_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True) or {}
    title = data.get("title")
    description = data.get("description")

    if title is not None and title.strip() == "":
        return jsonify({"error": "Title cannot be empty"}), 400

    if title is not None:
        task.title = title
    if description is not None:
        task.description = description

    db.session.commit()

    return jsonify(task.to_dict()), 200


@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return "", 204
