import hashlib
import mysql.connector

# 1. MySQL Database se Connect Karein
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Admin@1234",
    database="codealpha_cloud"
)
cursor = db.cursor()

def generate_hash(name, email):
    # Extra spaces aur capital letters hata kar ek unique hash banayein
    clean_string = f"{name.strip().lower()}|{email.strip().lower()}"
    return hashlib.sha256(clean_string.encode('utf-8')).hexdigest()

def add_record(name, email):
    # Validation: Empty naam ya galat email (False Positive) ko rokein
    if not name.strip() or "@" not in email:
        print(f"[REJECTED - False Positive/Invalid]: '{name}' | '{email}'")
        return

    record_hash = generate_hash(name, email)

    # Check karein ki yeh data pehle se database mein hai ya nahi
    cursor.execute("SELECT id FROM verified_records WHERE record_hash = %s", (record_hash,))
    if cursor.fetchone():
        print(f"[REJECTED - Redundant Data]: Duplicate entry for {email.strip()}")
        return

    # Sirf Unique aur Verified data database mein dalein
    sql = "INSERT INTO verified_records (record_hash, full_name, email) VALUES (%s, %s, %s)"
    cursor.execute(sql, (record_hash, name.strip(), email.strip().lower()))
    db.commit()
    print(f"[SUCCESS - Unique & Verified]: Added {name.strip()} ({email.strip().lower()})")

# --- Testing ---
if __name__ == "__main__":
    print("--- Starting Data Redundancy Validation ---\n")
    add_record("Sonal Kumar", "sonal@example.com")           # Unique -> Insert hoga
    add_record("Sonal Kumar", "sonal@example.com")           # Exact Duplicate -> Reject hoga
    add_record("  SONAL KUMAR ", "SONAL@EXAMPLE.COM")        # Formatting Duplicate -> Reject hoga
    add_record("", "invalid-email")                          # Invalid Data -> Reject hoga
    add_record("Rahul Verma", "rahul@example.com")           # Naya Unique -> Insert hoga
