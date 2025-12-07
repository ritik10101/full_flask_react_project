from flask import Flask

from extensions import db
from routes.comments import comments_bp
from routes.tasks import tasks_bp


def create_app(testing: bool = False) -> Flask:
    app = Flask(__name__)

    if testing:
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    else:
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    # Register blueprints
    app.register_blueprint(tasks_bp, url_prefix="/api")
    app.register_blueprint(comments_bp, url_prefix="/api")

    @app.route("/health", methods=["GET"])
    def health():
        return {"status": "ok"}, 200

    # Create tables for demo purposes (for a real project use migrations)
    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
