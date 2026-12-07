from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
from pathlib import Path

app = Flask(__name__)
DATABASE = Path(__file__).resolve().parent / "notes.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send note data as JSON."}), 400

    note_text = data.get("text")
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    note_text = note_text.strip()
    created_at = datetime.now().astimezone().isoformat(timespec="seconds")

    with get_db_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note_text, created_at)
        )
        note_id = cursor.lastrowid

    return jsonify({
        "id": note_id,
        "text": note_text,
        "created_at": created_at,
        "message": "Note saved successfully!"
    }), 201


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db_connection() as conn:
        notes = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(note) for note in notes])


create_table()

if __name__ == "__main__":
    app.run(debug=True)
