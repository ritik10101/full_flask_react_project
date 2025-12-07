from extensions import db
from models import Comment, Task


def create_task(title: str = "Sample Task", description: str = "Demo"):
    task = Task(title=title, description=description)
    db.session.add(task)
    db.session.commit()
    return task


def test_create_comment_success(client, app):
    with app.app_context():
        task = create_task()

        response = client.post(
            f"/api/tasks/{task.id}/comments",
            json={"content": "First comment"},
        )

        assert response.status_code == 201
        data = response.get_json()
        assert data["content"] == "First comment"
        assert data["task_id"] == task.id

        comment = db.session.get(Comment, data["id"])
        assert comment is not None
        assert comment.content == "First comment"


def test_create_comment_missing_content(client, app):
    with app.app_context():
        task = create_task()

        response = client.post(
            f"/api/tasks/{task.id}/comments",
            json={},
        )

        assert response.status_code == 400
        data = response.get_json()
        assert "Content is required" in data["error"]


def test_create_comment_task_not_found(client):
    response = client.post("/api/tasks/999/comments", json={"content": "Hello"})
    assert response.status_code == 404


def test_list_comments_empty(client, app):
    with app.app_context():
        task = create_task()

        response = client.get(f"/api/tasks/{task.id}/comments")
        assert response.status_code == 200
        assert response.get_json() == []


def test_list_comments_with_data(client, app):
    with app.app_context():
        task = create_task()

        c1 = Comment(task_id=task.id, content="c1")
        c2 = Comment(task_id=task.id, content="c2")
        db.session.add_all([c1, c2])
        db.session.commit()

        response = client.get(f"/api/tasks/{task.id}/comments")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        contents = [item["content"] for item in data]
        assert "c1" in contents and "c2" in contents


def test_update_comment_success(client, app):
    with app.app_context():
        task = create_task()
        comment = Comment(task_id=task.id, content="old")
        db.session.add(comment)
        db.session.commit()

        response = client.put(
            f"/api/tasks/{task.id}/comments/{comment.id}",
            json={"content": "updated"},
        )

        assert response.status_code == 200
        data = response.get_json()
        assert data["content"] == "updated"

        refreshed = db.session.get(Comment, comment.id)
        assert refreshed.content == "updated"


def test_update_comment_not_found(client, app):
    with app.app_context():
        task = create_task()

        response = client.put(
            f"/api/tasks/{task.id}/comments/999",
            json={"content": "updated"},
        )

        assert response.status_code == 404


def test_update_comment_task_not_found(client, app):
    response = client.put(
        "/api/tasks/999/comments/1",
        json={"content": "updated"},
    )
    assert response.status_code == 404


def test_delete_comment_success(client, app):
    with app.app_context():
        task = create_task()
        comment = Comment(task_id=task.id, content="to delete")
        db.session.add(comment)
        db.session.commit()

        response = client.delete(f"/api/tasks/{task.id}/comments/{comment.id}")
        assert response.status_code == 204

        deleted = db.session.get(Comment, comment.id)
        assert deleted is None


def test_delete_comment_not_found(client, app):
    with app.app_context():
        task = create_task()

        response = client.delete(f"/api/tasks/{task.id}/comments/999")
        assert response.status_code == 404


def test_get_comment_success(client, app):
    with app.app_context():
        task = create_task()
        comment = Comment(task_id=task.id, content="hello")
        db.session.add(comment)
        db.session.commit()

        response = client.get(f"/api/tasks/{task.id}/comments/{comment.id}")
        assert response.status_code == 200
        data = response.get_json()
        assert data["id"] == comment.id
        assert data["content"] == "hello"


def test_get_comment_not_found(client, app):
    with app.app_context():
        task = create_task()

        response = client.get(f"/api/tasks/{task.id}/comments/999")
        assert response.status_code == 404
