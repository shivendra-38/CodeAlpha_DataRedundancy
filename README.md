# Data Redundancy Removal System

A cloud-connected data validation and deduplication web application developed using **Python, Flask, SHA-256 hashing, and Microsoft Azure Database for MySQL** as part of the CodeAlpha Cloud Computing Internship.

The application validates incoming records, normalizes user input, identifies duplicate records, and stores verified unique entries in a cloud database.

## 🚀 Features

- **Input Validation:** Validates names and email addresses before database insertion.
- **Input Normalization:** Removes extra whitespace and standardizes letter casing to reduce formatting-related inconsistencies.
- **SHA-256 Hashing:** Generates a 64-character SHA-256 hash using normalized record data.
- **Duplicate Detection:** Checks existing records using name and email matching.
- **Cloud Database Integration:** Connects the Flask application to Microsoft Azure Database for MySQL.
- **Database-Level Protection:** Uses a UNIQUE constraint on the record hash to prevent identical hashed records from being stored.
- **Dynamic Dashboard:** Displays verified records stored in the database.
- **Record Management:** Allows users to delete existing records through the web interface.

## 🛠️ Tech Stack

- **Programming Language:** Python 3
- **Web Framework:** Flask
- **Cloud Platform:** Microsoft Azure
- **Database:** Azure Database for MySQL
- **Python Libraries:** Flask, mysql-connector-python, hashlib, re

## 📂 Project Structure

```text
CodeAlpha_DataRedundancy/
│
├── app.py
├── schema.sql
├── README.md
│
├── Screenshot 2026-12-27 093928.png
├── Screenshot 2026-12-27 112200.png
└── azure_dashboard.png
```

## ⚙️ How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/shivendra-38/CodeAlpha_DataRedundancy.git
cd CodeAlpha_DataRedundancy
```

### 2. Install Dependencies

```bash
py -m pip install Flask mysql-connector-python
```

### 3. Configure Database Credentials

Configure the Azure MySQL connection using environment variables.

Do not store database passwords or secret keys directly in the source code or commit them to GitHub.

### 4. Set Up the Database

Execute the SQL commands in `schema.sql` using MySQL Workbench or an appropriate MySQL client.

### 5. Run the Application

```bash
py app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

**Note:** The Azure MySQL server must be running and accessible for cloud database operations.

## ☁️ Cloud Integration

The application is integrated with Microsoft Azure Database for MySQL to store and retrieve verified records from a cloud-hosted database.

## 🎯 Project Objective

The objective of this project is to improve database accuracy and efficiency by validating incoming records, identifying redundant data, and preventing duplicate entries.

## 👨‍💻 Internship

**CodeAlpha – Cloud Computing Internship**

Task 1: Data Redundancy Removal System

## 🔗 GitHub Repository

https://github.com/shivendra-38/CodeAlpha_DataRedundancy
