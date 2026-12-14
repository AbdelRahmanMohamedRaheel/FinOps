from flask import Flask, render_template, jsonify
from flask_login import login_required, current_user
from sqlalchemy import text, func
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
    from app.transactions import tx_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(tx_bp)
    from app.models import Transaction, Category

    @app.route("/")
    @login_required
    def index():
        transactions = (
            Transaction.query.filter_by(user_id=current_user.id)
            .order_by(Transaction.date.desc(), Transaction.id.desc())
            .limit(10).all()
        )
        categories = Category.query.filter(
            (Category.user_id.is_(None)) | (Category.user_id == current_user.id)
        ).all()

        def total(tx_type):
            return db.session.query(func.coalesce(func.sum(Transaction.amount), 0)).filter(
                Transaction.user_id == current_user.id,
                Transaction.type == tx_type,
            ).scalar()

        income, expenses = total("income"), total("expense")

        return render_template(
            "index.html",
            transactions=transactions,
            categories=categories,
            cat_names={c.id: c.name for c in categories},
            income=income, expenses=expenses, balance=income - expenses,
        )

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
        for name in ["Food", "Transport", "Shopping", "Bills"]:
            exists = Category.query.filter_by(name=name, user_id=None).first()
            if not exists:
                db.session.add(Category(name=name))
        db.session.commit()
        print("Default categories are ready")

    return app