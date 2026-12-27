# Data Redundancy Removal System

A cloud-ready data validation and deduplication system built with **Python** and **MySQL** (compatible with **AWS RDS**). This project prevents duplicate entries and false positives from entering a database by normalizing incoming records and generating unique **SHA-256** cryptographic hashes.

## 🚀 Features
- **Input Normalization:** Strips extra whitespace and standardizes casing to catch formatting false positives (e.g., `"  SONAL KUMAR "` vs `"Sonal Kumar"`).
- **Cryptographic Hashing:** Generates a 64-character SHA-256 hash for every record to enforce strict uniqueness.
- **Database-Level Protection:** Uses a `UNIQUE` constraint on `record_hash` in MySQL to guarantee zero duplicate storage.
- **Data Validation:** Filters out malformed or incomplete entries before database insertion.

## 🛠️ Tech Stack
- **Language:** Python 3
- **Database:** MySQL 8.0 / AWS RDS
- **Libraries:** `mysql-connector-python`, `hashlib`

## 📂 Project Structure
```text
CodeAlpha_DataRedundancy/
├── app/
│   └── app.py               # Main validation and deduplication script
├── database/
│   └── schema.sql           # SQL script to create database and table
├── screenshot/
│   ├── terminal_output.png  # Execution logs showing unique vs rejected entries
│   └── database_result.png  # MySQL Workbench verified records output
└── README.md                # Project documentation
```

## ⚙️ How to Run Locally
1. **Set up the Database:**
   Run the SQL commands in `database/schema.sql` using MySQL Workbench.
2. **Install Dependencies:**
   ```bash
   pip install mysql-connector-python
   ```
3. **Configure Credentials:**
   Update your MySQL host, username, and password in `app/app.py`.
4. **Execute the Script:**
   ```bash
   py app/app.py
   ```
