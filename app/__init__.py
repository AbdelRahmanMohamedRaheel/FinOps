from flask import Flask, render_template
from app.config import Config
from app.extensions import db, migrate, login_manager


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from app import models  # noqa: F401

    @app.route("/")
    def index():
        return render_template("index.html")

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