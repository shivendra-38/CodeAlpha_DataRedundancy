import hashlib
import re

import mysql.connector
from mysql.connector import Error
from flask import Flask, request, render_template_string, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "CHANGE_THIS_TO_A_RANDOM_SECRET_KEY"

# 1. Replace the host with your Azure MySQL server name.
# 2. Replace the password with your NEW MySQL password.
# Do not include https:// in the host.
DB_CONFIG = {
    "host": "codealpha-shivendra-db.mysql.database.azure.com",
    "user": "codealphaadmin",
    "password": "Admin@1234",
    "database": "codealpha_cloud",
    "port": 3306,
    "connection_timeout": 10,
    "ssl_disabled": False,
}


def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cloud Data Redundancy Removal System | Azure</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: Inter, sans-serif; }
        body { background: linear-gradient(135deg,#0f172a,#1e293b); color:#f8fafc; min-height:100vh; padding:40px 20px; }
        .container { max-width:860px; margin:auto; }
        .header { display:flex; justify-content:space-between; align-items:center; margin-bottom:24px; flex-wrap:wrap; gap:12px; }
        .header h1 { font-size:24px; color:#fff; }
        .header p { font-size:13px; color:#94a3b8; margin-top:4px; }
        .cloud-badge { background:rgba(14,165,233,.15); border:1px solid rgba(56,189,248,.4); color:#38bdf8; padding:8px 14px; border-radius:999px; font-size:12px; font-weight:600; }
        .stats-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:16px; margin-bottom:24px; }
        .stat-card,.card { background:rgba(30,41,59,.85); border:1px solid #334155; border-radius:12px; padding:20px; }
        .stat-label { font-size:12px; color:#94a3b8; text-transform:uppercase; }
        .stat-value { font-size:24px; font-weight:700; margin-top:6px; }
        .card { border-radius:16px; padding:28px; margin-bottom:24px; }
        .card-title { font-size:16px; font-weight:600; margin-bottom:18px; }
        .form-grid { display:grid; grid-template-columns:1fr 1fr auto; gap:12px; }
        @media(max-width:680px) { .form-grid { grid-template-columns:1fr; } }
        input { background:#0f172a; border:1px solid #475569; color:#fff; padding:12px 16px; border-radius:8px; font-size:14px; min-width:0; }
        input:focus { outline:1px solid #38bdf8; }
        .btn-primary { background:linear-gradient(135deg,#0284c7,#2563eb); color:#fff; border:0; padding:12px 22px; border-radius:8px; font-weight:600; cursor:pointer; }
        .btn-delete { background:rgba(239,68,68,.15); color:#f87171; border:1px solid rgba(239,68,68,.3); padding:6px 12px; border-radius:6px; cursor:pointer; }
        .alert { margin-top:16px; padding:14px 16px; border-radius:8px; font-size:14px; }
        .success { background:rgba(34,197,94,.15); border:1px solid rgba(34,197,94,.4); color:#4ade80; }
        .rejected,.error { background:rgba(239,68,68,.15); border:1px solid rgba(239,68,68,.4); color:#f87171; }
        .table-wrap { overflow-x:auto; }
        table { width:100%; border-collapse:collapse; }
        th,td { text-align:left; padding:12px 14px; border-bottom:1px solid #334155; font-size:14px; }
        th { color:#94a3b8; font-size:12px; text-transform:uppercase; }
        .status-pill { background:rgba(34,197,94,.15); color:#4ade80; padding:4px 10px; border-radius:999px; font-size:12px; }
        .empty-state { text-align:center; padding:30px; color:#94a3b8; }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <div>
            <h1>Cloud Data Redundancy System</h1>
            <p>Strict Name &amp; Email Deduplication Engine (SHA-256)</p>
        </div>
        <div class="cloud-badge">● Azure Cloud MySQL</div>
    </div>

    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-label">Verified Unique Records</div>
            <div class="stat-value">{{ records|length }}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Deduplication Mode</div>
            <div class="stat-value" style="font-size:18px;color:#38bdf8;">Strict (Name OR Email)</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Cloud Database</div>
            <div class="stat-value" style="font-size:18px;color:#4ade80;">Azure MySQL</div>
        </div>
    </div>

    <div class="card">
        <div class="card-title">Ingest &amp; Validate New Record</div>
        <form method="POST" action="{{ url_for('index') }}" class="form-grid">
            <input type="text" name="name" placeholder="Full Name" maxlength="255" required>
            <input type="email" name="email" placeholder="Email Address" maxlength="320" required>
            <button type="submit" class="btn-primary">Validate &amp; Store</button>
        </form>
        {% with messages = get_flashed_messages(with_categories=true) %}
          {% for category, message in messages %}
            <div class="alert {{ category }}">{{ message }}</div>
          {% endfor %}
        {% endwith %}
    </div>

    <div class="card">
        <div class="card-title">Azure Cloud Database — Verified Entries</div>
        {% if records %}
        <div class="table-wrap">
        <table>
            <thead><tr><th>ID</th><th>Full Name</th><th>Email Address</th><th>Status</th><th>Action</th></tr></thead>
            <tbody>
            {% for row in records %}
                <tr>
                    <td>#{{ row[0] }}</td>
                    <td>{{ row[1] }}</td>
                    <td>{{ row[2] }}</td>
                    <td><span class="status-pill">✓ {{ row[3] }}</span></td>
                    <td>
                        <form method="POST" action="{{ url_for('delete_record', record_id=row[0]) }}" onsubmit="return confirm('Delete this record?');">
                            <button type="submit" class="btn-delete">Delete</button>
                        </form>
                    </td>
                </tr>
            {% endfor %}
            </tbody>
        </table>
        </div>
        {% else %}
        <div class="empty-state">No records stored in Azure Cloud yet. Add your first unique entry above!</div>
        {% endif %}
    </div>
</div>
</body>
</html>
"""


def generate_hash(name, email):
    value = f"{name.strip().lower()}|{email.strip().lower()}"
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()

        if not name or len(name) > 255 or not valid_email(email):
            flash("Please enter a valid name and email address.", "rejected")
            return redirect(url_for("index"))

        try:
            db = get_db_connection()
            cursor = db.cursor()

            cursor.execute(
                """
                SELECT full_name, email
                FROM verified_records
                WHERE LOWER(full_name) = %s OR LOWER(email) = %s
                LIMIT 1
                """,
                (name.lower(), email),
            )
            existing = cursor.fetchone()

            if existing:
                if existing[0].lower() == name.lower() and existing[1].lower() == email:
                    reason = "Both name and email already exist."
                elif existing[0].lower() == name.lower():
                    reason = f"Name '{name}' already exists."
                else:
                    reason = f"Email '{email}' already exists."
                flash(f"Rejected (Redundant Data): {reason}", "rejected")
            else:
                record_hash = generate_hash(name, email)
                cursor.execute(
                    """
                    INSERT INTO verified_records (record_hash, full_name, email)
                    VALUES (%s, %s, %s)
                    """,
                    (record_hash, name, email),
                )
                db.commit()
                flash(f"Success: '{name}' securely stored.", "success")

            cursor.close()
            db.close()

        except (Error, RuntimeError):
            app.logger.exception("Database operation failed")
            flash("Database error. Check Azure server name, login, firewall, and table.", "error")

        return redirect(url_for("index"))

    records = []
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            "SELECT id, full_name, email, status FROM verified_records ORDER BY id DESC"
        )
        records = cursor.fetchall()
        cursor.close()
        db.close()
    except (Error, RuntimeError):
        app.logger.exception("Could not load records")
        flash("Could not connect to Azure MySQL. Check database settings.", "error")

    return render_template_string(HTML_PAGE, records=records)


@app.route("/delete/<int:record_id>", methods=["POST"])
def delete_record(record_id):
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM verified_records WHERE id = %s", (record_id,))
        db.commit()
        cursor.close()
        db.close()
        flash("Record deleted successfully.", "success")
    except (Error, RuntimeError):
        app.logger.exception("Delete operation failed")
        flash("Could not delete the record. Check the database connection.", "error")

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
