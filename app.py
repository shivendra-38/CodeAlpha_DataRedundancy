import hashlib
import mysql.connector
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Admin@1234",
    database="codealpha_cloud"
)
cursor = db.cursor()

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Data Redundancy Removal System</title>
    <style>
        body { font-family: Arial; background: #f4f6f9; padding: 40px; }
        .box { max-width: 500px; margin: auto; background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        input { width: 100%; padding: 10px; margin: 8px 0; box-sizing: border-box; }
        button { width: 100%; padding: 10px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; }
        .msg { padding: 12px; margin-top: 15px; border-radius: 5px; font-weight: bold; }
        .success { background: #d4edda; color: #155724; }
        .rejected { background: #f8d7da; color: #721c24; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; font-size: 14px; }
    </style>
</head>
<body>
<div class="box">
    <h2>Cloud Data Redundancy System</h2>
    <form method="POST">
        <input type="text" name="name" placeholder="Enter Full Name" required>
        <input type="text" name="email" placeholder="Enter Email Address" required>
        <button type="submit">Validate & Store Data</button>
    </form>
    {% if message %}
        <div class="msg {{ status_class }}">{{ message }}</div>
    {% endif %}
    <h3>Verified Unique Records in Database:</h3>
    <table>
        <tr><th>ID</th><th>Name</th><th>Email</th><th>Status</th></tr>
        {% for row in records %}
        <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[3] }}</td></tr>
        {% endfor %}
    </table>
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
            message = f"REJECTED (False Positive / Invalid Data): '{name}' | '{email}'"
            status_class = "rejected"
        else:
            record_hash = generate_hash(name, email)
            cursor.execute("SELECT id FROM verified_records WHERE record_hash = %s", (record_hash,))
            if cursor.fetchone():
                message = f"REJECTED (Redundant Data): '{email.strip()}' pehle se database mein hai!"
                status_class = "rejected"
            else:
                sql = "INSERT INTO verified_records (record_hash, full_name, email) VALUES (%s, %s, %s)"
                cursor.execute(sql, (record_hash, name.strip(), email.strip().lower()))
                db.commit()
                message = f"SUCCESS (Unique & Verified): {name.strip()} ko database mein add kar diya gaya!"
                status_class = "success"

    cursor.execute("SELECT id, full_name, email, status FROM verified_records ORDER BY id DESC")
    records = cursor.fetchall()
    return render_template_string(HTML_PAGE, message=message, status_class=status_class, records=records)

if __name__ == "__main__":
    app.run(debug=True)
