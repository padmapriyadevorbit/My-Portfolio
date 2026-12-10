"""
Sripadma Priya — Generative AI Engineer Portfolio (Flask edition).

Serves the single-page portfolio and stores contact-form messages
in a local SQLite database (messages.db).

Run:
    pip install -r requirements.txt
    python app.py
    open http://127.0.0.1:5000
"""
import os
import re
import sqlite3
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "messages.db")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )"""
        )


init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.post("/api/contact")
def contact():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    subject = str(data.get("subject", "")).strip()
    message = str(data.get("message", "")).strip()

    errors = {}
    if len(name) < 2:
        errors["name"] = "Please enter your name."
    if not EMAIL_RE.match(email):
        errors["email"] = "Please enter a valid email address."
    if len(subject) < 3:
        errors["subject"] = "Please enter a subject."
    if len(message) < 10:
        errors["message"] = "Message should be at least 10 characters."
    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            "INSERT INTO messages (name, email, subject, message, created_at) VALUES (?, ?, ?, ?, ?)",
            (name, email, subject, message, datetime.now(timezone.utc).isoformat()),
        )
    return jsonify({"ok": True, "message": "Message received successfully."})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
