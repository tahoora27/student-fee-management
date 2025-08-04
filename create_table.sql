CREATE DATABASE IF NOT EXISTS student_db;
USE student_db;

CREATE TABLE IF NOT EXISTS student_fees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    name VARCHAR(100),
    course VARCHAR(50),
    base_fee INT,
    hostel BOOLEAN,
    transport BOOLEAN,
    library BOOLEAN,
    additional_fees INT,
    total_fee INT
);
