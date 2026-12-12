from flask import Flask, render_template, jsonify
from flask_login import login_required
from sqlalchemy import text
from app.config import Config
from app.extensions import db, migrate, login_manager


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from app import models  # noqa: F401
    from app.auth import auth_bp
    app.register_blueprint(auth_bp)

    @app.route("/")
    @login_required
    def index():
        return render_template("index.html")

    @app.route("/health")
    def health():
        try:
            db.session.execute(text("SELECT 1"))
            return jsonify(status="ok", database="up"), 200
        except Exception:
            db.session.rollback()
            return jsonify(status="error", database="down"), 503

    @app.cli.command("seed")
    def seed():
        from app.models import Category

        for name in ["Food", "Transport", "Shopping", "Bills"]:
            exists = Category.query.filter_by(name=name, user_id=None).first()
            if not exists:
                db.session.add(Category(name=name))
        db.session.commit()
        print("Default categories are ready")

    return app