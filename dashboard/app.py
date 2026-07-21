import sys
from pathlib import Path

# Agregar la raíz del proyecto al PATH
ROOT = Path(__file__).parent.parent
sys.path.append(str(ROOT))

from flask import Flask, render_template, request, redirect, url_for, send_file
import sqlite3
import csv
from io import StringIO

from services.sync_service import SyncService

app = Flask(__name__)

DB_PATH = ROOT / "data" / "bit.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    search = request.args.get("search", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    conn = get_db_connection()

    query = """
        SELECT p.*, i.name as investor_name
        FROM posts p
        JOIN investors i ON p.investor_id = i.id
        WHERE 1=1
    """

    params = []

    if search:
        query += " AND p.text LIKE ?"
        params.append(f"%{search}%")

    if start_date:
        query += " AND DATE(p.posted_at) >= DATE(?)"
        params.append(start_date)

    if end_date:
        query += " AND DATE(p.posted_at) <= DATE(?)"
        params.append(end_date)

    query += """
    ORDER BY
        CASE
            WHEN p.posted_at IS NULL OR p.posted_at = ''
            THEN 1
            ELSE 0
        END,
        datetime(p.posted_at) DESC
"""

    posts = conn.execute(query, params).fetchall()

    stats = conn.execute(
        """
        SELECT
            COUNT(*) as total_posts,
            COUNT(DISTINCT investor_id) as total_investors,
            COUNT(CASE WHEN deleted = 1 THEN 1 END) as deleted_posts
        FROM posts
        """
    ).fetchone()

    activity = conn.execute(
        """
        SELECT DATE(posted_at) as date, COUNT(*) as count
        FROM posts
        GROUP BY DATE(posted_at)
        ORDER BY DATE(posted_at)
        """
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        posts=posts,
        stats=stats,
        activity=activity,
        search=search,
        start_date=start_date,
        end_date=end_date
    )


@app.route("/sync")
def sync():
    service = SyncService()
    service.sync_all()
    service.close()

    return redirect(url_for("index"))


@app.route("/export")
def export_csv():
    conn = get_db_connection()

    posts = conn.execute(
        """
        SELECT p.*, i.name as investor_name
        FROM posts p
        JOIN investors i ON p.investor_id = i.id
        ORDER BY p.posted_at DESC
        """
    ).fetchall()

    conn.close()

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Inversor",
        "Fecha",
        "Texto",
        "URL"
    ])

    for post in posts:
        writer.writerow([
            post["investor_name"],
            post["posted_at"],
            post["text"],
            post["url"]
        ])

    output.seek(0)

    return send_file(
        StringIO(output.getvalue()),
        mimetype="text/csv",
        as_attachment=True,
        download_name="bit_posts.csv"
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)