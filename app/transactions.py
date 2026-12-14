from datetime import date
from decimal import Decimal, InvalidOperation
from flask import Blueprint, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Transaction, Category

tx_bp = Blueprint("transactions", __name__)


@tx_bp.route("/transactions/add", methods=["POST"])
@login_required
def add_transaction():
    tx_type = request.form.get("type")
    description = request.form.get("description", "").strip()
    category_id = request.form.get("category_id", type=int)

    try:
        amount = Decimal(request.form.get("amount", ""))
    except InvalidOperation:
        flash("Invalid amount.", "danger")
        return redirect(url_for("index"))

    if amount <= 0 or tx_type not in ("income", "expense"):
        flash("Invalid transaction data.", "danger")
        return redirect(url_for("index"))

    try:
        tx_date = date.fromisoformat(request.form.get("date", ""))
    except ValueError:
        tx_date = date.today()

    if category_id:
        category = db.session.get(Category, category_id)
        if not category or category.user_id not in (None, current_user.id):
            category_id = None

    db.session.add(Transaction(
        amount=amount, type=tx_type, date=tx_date,
        description=description, category_id=category_id,
        user_id=current_user.id,
    ))
    db.session.commit()
    flash("Transaction added.", "success")
    return redirect(url_for("index"))