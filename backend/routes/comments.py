from flask import Blueprint, jsonify, request

from extensions import db
from models import Comment, Task

comments_bp = Blueprint("comments", __name__)


def _get_task_or_404(task_id: int) -> Task | None:
    task = db.session.get(Task, task_id)
    if task is None:
        return None
    return task


def _get_comment_or_404(task_id: int, comment_id: int) -> Comment | None:
    comment = db.session.get(Comment, comment_id)
    if comment is None or comment.task_id != task_id:
        return None
    return comment


@comments_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def list_comments(task_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.id.asc()).all()
    return jsonify([c.to_dict() for c in comments]), 200


@comments_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def create_comment(task_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True) or {}
    content = data.get("content")

    if content is None or str(content).strip() == "":
        return jsonify({"error": "Content is required"}), 400

    comment = Comment(task_id=task_id, content=content)
    db.session.add(comment)
    db.session.commit()

    return jsonify(comment.to_dict()), 201


@comments_bp.route("/tasks/<int:task_id>/comments/<int:comment_id>", methods=["GET"])
def get_comment(task_id: int, comment_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    comment = _get_comment_or_404(task_id, comment_id)
    if comment is None:
        return jsonify({"error": "Comment not found"}), 404

    return jsonify(comment.to_dict()), 200


@comments_bp.route("/tasks/<int:task_id>/comments/<int:comment_id>", methods=["PUT", "PATCH"])
def update_comment(task_id: int, comment_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    comment = _get_comment_or_404(task_id, comment_id)
    if comment is None:
        return jsonify({"error": "Comment not found"}), 404

    data = request.get_json(silent=True) or {}
    content = data.get("content")

    if content is None or str(content).strip() == "":
        return jsonify({"error": "Content is required"}), 400

    comment.content = content
    db.session.commit()

    return jsonify(comment.to_dict()), 200


@comments_bp.route("/tasks/<int:task_id>/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(task_id: int, comment_id: int):
    task = _get_task_or_404(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    comment = _get_comment_or_404(task_id, comment_id)
    if comment is None:
        return jsonify({"error": "Comment not found"}), 404

    db.session.delete(comment)
    db.session.commit()

    return "", 204
