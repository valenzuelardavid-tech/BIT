import sys
from pathlib import Path

# Agregar la raíz del proyecto al PATH
ROOT = Path(__file__).parent.parent
sys.path.append(str(ROOT))

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

from services.sync_service import SyncService

app = Flask(__name__)

ROOT = Path(__file__).parent.parent
DB_PATH = ROOT / "data" / "bit.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    search = request.args.get("search", "")

    conn = get_db_connection()

    if search:
        posts = conn.execute(
            """
            SELECT p.*, i.name as investor_name
            FROM posts p
            JOIN investors i ON p.investor_id = i.id
            WHERE p.text LIKE ?
            ORDER BY p.posted_at DESC
            """,
            (f"%{search}%",)
        ).fetchall()
    else:
        posts = conn.execute(
            """
            SELECT p.*, i.name as investor_name
            FROM posts p
            JOIN investors i ON p.investor_id = i.id
            ORDER BY p.posted_at DESC
            """
        ).fetchall()

    stats = conn.execute(
        """
        SELECT
            COUNT(*) as total_posts,
            COUNT(DISTINCT investor_id) as total_investors
        FROM posts
        """
    ).fetchone()

    conn.close()

    return render_template(
        "index.html",
        posts=posts,
        stats=stats,
        search=search
    )


@app.route("/sync")
def sync():
    service = SyncService()
    service.sync_all()
    service.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)