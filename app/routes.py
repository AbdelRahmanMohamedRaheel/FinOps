from app import app
from flask import render_template

@app.route("/")
def home():
    return render_template("index.html")

@app.route("./health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify(status="ok", database="up"), 200
    except Exception:
        db.session.rollback()
        return jsonify(status="error", database="down"), 503    

    return app        