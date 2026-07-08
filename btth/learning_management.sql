CREATE DATABASE learning_management;
USE learning_management;

CREATE TABLE IF NOT EXISTS documents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    subject VARCHAR(255) NOT NULL,
    document_type VARCHAR(100) NOT NULL,
    file_url VARCHAR(500) NOT NULL
);

INSERT INTO documents (title, subject, document_type, file_url) VALUES
('Slide Session 01: Course Orientation', 'FastAPI & MySQL', 'Slide', 'https://drive.google.com/file/d/sample1'),
('Bài tập tổng hợp API quản lý tài liệu', 'FastAPI & MySQL', 'Homework', 'https://drive.google.com/file/d/sample2'),
('Cheatsheet SQLAlchemy ORM', 'Python Backend', 'Document', 'https://drive.google.com/file/d/sample3');