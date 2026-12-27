CREATE DATABASE IF NOT EXISTS codealpha_cloud;
USE codealpha_cloud;

CREATE TABLE IF NOT EXISTS verified_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    record_hash VARCHAR(64) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    status VARCHAR(50) DEFAULT 'Verified Unique',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
