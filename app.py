import hashlib
import mysql.connector
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Azure Cloud MySQL Database connection
db = mysql.connector.connect(
    host="codealpha-shivendra-db.mysql.database.azure.com",
    user="codealphaadmin",
    password="Admin@1234",
    database="codealpha_cloud"
)
cursor = db.cursor()

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cloud Data Redundancy Removal System | Azure</title>
    <link href="https://googleapis.com" rel="stylesheet">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; }
        body {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #f8fafc;
            min-height: 100vh;
            padding: 40px 20px;
        }
        .container { max-width: 820px; margin: auto; }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 24px;
            flex-wrap: wrap;
            gap: 12px;
        }
        .header h1 { font-size: 24px; font-weight: 700; color: #ffffff; }
        .header p { font-size: 13px; color: #94a3b8; margin-top: 4px; }
        .cloud-badge {
            background: rgba(14, 165, 233, 0.15);
            border: 1px solid rgba(56, 189, 248, 0.4);
            color: #38bdf8;
            padding: 8px 14px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .dot { height: 8px; width: 8px; background: #22c55e; border-radius: 50%; display: inline-block; box-shadow: 0 0 8px #22c55e; }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 16px;
            margin-bottom: 24px;
        }
        .stat-card {
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid #334155;
            padding: 18px;
            border-radius: 12px;
        }
        .stat-label { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.5px; }
        .stat-value { font-size: 24px; font-weight: 700; color: #f8fafc; margin-top: 6px; }
        
        .card {
            background: rgba(30, 41, 59, 0.85);
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 28px;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3);
            margin-bottom: 24px;
        }
        .card-title { font-size: 16px; font-weight: 600; margin-bottom: 18px; color: #e2e8f0; }
        
        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr auto;
            gap: 12px;
        }
        @media (max-width: 680px) { .form-grid { grid-template-columns: 1fr; } }
        
        input {
            background: #0f172a;
            border: 1px solid #475569;
            color: #ffffff;
            padding: 12px 16px;
            border-radius: 8px;
            font-size: 14px;
            outline: none;
            transition: border 0.2s;
        }
        input:focus { border-color: #38bdf8; }
        input::placeholder { color: #64748b; }
        
        button {
            background: linear-gradient(135deg, #0284c7, #2563eb);
            color: white;
            border: none;
            padding: 12px 22px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: opacity 0.2s;
            white-space: nowrap;
        }
        button:hover { opacity: 0.9; }
        
        .alert {
            margin-top: 16px;
            padding: 14px 16px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .success { background: rgba(34, 197, 94, 0.15); border: 1px solid rgba(34, 197, 94, 0.4); color: #4ade80; }
        .rejected { background: rgba(239, 68, 68, 0.15); border: 1px solid rgba(239, 68, 68, 0.4); color: #f87171; }
        
        table { width: 100%; border-collapse: collapse; }
        th {
            text-align: left;
            padding: 12px 14px;
            font-size: 12px;
            text-transform: uppercase;
            color: #94a3b8;
            border-bottom: 1px solid #334155;
        }
        td {
            padding: 14px;
            font-size: 14px;
            color: #e2e8f0;
            border-bottom: 1px solid #1e293b;
        }
        tr:hover td { background: rgba(51, 65, 85, 0.3); }
        .status-pill {
            background: rgba(34, 197, 94, 0.15);
            color: #4ade80;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 600;
        }
        .empty-state { text-align: center; padding: 30px; color: #64748b; font-size: 14px; }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <div>
            <h1>Cloud Data Redundancy System</h1>
            <p>SHA-256 Cryptographic Deduplication & Validation Engine</p>
        </div>
        <div class="cloud-badge">
            <span class="dot"></span> Azure Cloud MySQL Active
        </div>
    </div>

    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-label">Verified Unique Records</div>
            <div class="stat-value">{{ records|length }}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Hashing Algorithm</div>
            <div class="stat-value" style="font-size: 20px; color: #38bdf8;">SHA-256</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Duplicate Protection</div>
            <div class="stat-value" style="font-size: 20px; color: #4ade80;">Enabled</div>
        </div>
    </div>

    <div class="card">
        <div class="card-title">Ingest & Validate New Record</div>
        <form method="POST" class="form-grid">
            <input type="text" name="name" placeholder="Full Name (e.g. Shivendra Mahto)" required>
            <input type="text" name="email" placeholder="Email Address (e.g. user@domain.com)" required>
            <button type="submit">Validate & Store</button>
        </form>

        {% if message %}
            <div class="alert {{ status_class }}">
                <span>{{ "✓" if status_class == "success" else "✕" }}</span>
                <span>{{ message }}</span>
            </div>
        {% endif %}
    </div>

    <div class="card">
        <div class="card-title">Azure Cloud Database — Verified Entries</div>
        {% if records %}
        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Full Name</th>
                    <th>Email Address</th>
                    <th>Validation Status</th>
                </tr>
            </thead>
            <tbody>
                {% for row in records %}
                <tr>
                    <td style="color: #94a3b8;">#{{ row[0] }}</td>
                    <td style="font-weight: 500;">{{ row[1] }}</td>
                    <td style="color: #cbd5e1;">{{ row[2] }}</td>
                    <td><span class="status-pill">✓ {{ row[3] }}</span></td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% else %}
        <div class="empty-state">No records stored in Azure Cloud yet. Add your first unique entry above!</div>
        {% endif %}
    </div>
</div>
</body>
</html>
"""

def generate_hash(name, email):
    clean_string = f"{name.strip().lower()}|{email.strip().lower()}"
    return hashlib.sha256(clean_string.encode('utf-8')).hexdigest()

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    status_class = ""
    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")

        if not name.strip() or "@" not in email:
            message = f"Rejected (False Positive / Invalid Format): '{name}' | '{email}'"
            status_class = "rejected"
        else:
            record_hash = generate_hash(name, email)
            cursor.execute("SELECT id FROM verified_records WHERE record_hash = %s", (record_hash,))
            if cursor.fetchone():
                message = f"Rejected (Redundant Data Detected): '{email.strip()}' already exists in Azure Cloud!"
                status_class = "rejected"
            else:
                sql = "INSERT INTO verified_records (record_hash, full_name, email) VALUES (%s, %s, %s)"
                cursor.execute(sql, (record_hash, name.strip(), email.strip().lower()))
                db.commit()
                message = f"Success (Unique & Verified): '{name.strip()}' securely stored in Azure Cloud!"
                status_class = "success"

    cursor.execute("SELECT id, full_name, email, status FROM verified_records ORDER BY id DESC")
    records = cursor.fetchall()
    return render_template_string(HTML_PAGE, message=message, status_class=status_class, records=records)

if __name__ == "__main__":
    app.run(debug=True)
