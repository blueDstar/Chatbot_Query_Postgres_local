-- Xem dữ liệu
SELECT * FROM person;
SELECT * FROM person LIMIT 10;
SELECT id, first_name, last_name FROM person;
SELECT email FROM person;
-- Lọc dữ liệu
SELECT * FROM person WHERE id = 1;
SELECT * FROM person WHERE first_name = 'Van';
SELECT * FROM person WHERE country = 'Vietnam';
SELECT * FROM person WHERE gender = 'Male';
SELECT * FROM person WHERE email = 'abc@gmail.com';
-- Tìm gần đúng trong dữ liệu
SELECT * FROM person WHERE first_name LIKE 'A%';
SELECT * FROM person WHERE last_name LIKE '%n';
SELECT * FROM person WHERE country ILIKE '%viet%';
SELECT * FROM person WHERE email ILIKE '%gmail%';
-- Lọc vứi nhiều điều kiện
SELECT * FROM person WHERE gender = 'Male' AND country = 'Vietnam';
SELECT * FROM person WHERE country = 'China' OR country = 'Japan';
SELECT * FROM person WHERE id BETWEEN 5 AND 15;
SELECT * FROM person WHERE country IN ('Vietnam', 'China', 'Japan');
--Sắp xếp dữ liệu
SELECT * FROM person ORDER BY id ASC;
SELECT * FROM person ORDER BY id DESC;
SELECT * FROM person ORDER BY first_name ASC;
SELECT * FROM person ORDER BY last_name DESC;
-- Giới hạn số dòng
SELECT * FROM person LIMIT 5;
SELECT * FROM person WHERE country = 'China' LIMIT 10;
SELECT id, first_name, last_name FROM person WHERE country = 'Vietnam' LIMIT 10;
-- Đếm số liệu
SELECT COUNT(*) FROM person;
SELECT COUNT(*) FROM person WHERE country = 'Vietnam';
SELECT COUNT(*) FROM person WHERE gender = 'Male';
-- Nhóm dữ liệu
SELECT country, COUNT(*) FROM person GROUP BY country;
SELECT gender, COUNT(*) FROM person GROUP BY gender;
SELECT country, COUNT(*) AS total
FROM person
GROUP BY country
ORDER BY total DESC;
-- Không trùng dữ liệu
SELECT DISTINCT country FROM person;
SELECT DISTINCT gender FROM person;
-- Đổi tên cột, ghép cột
SELECT first_name AS ten, last_name AS ho, country AS quoc_gia FROM person;
SELECT first_name || ' ' || last_name AS full_name FROM person;
SELECT first_name || ' ' || last_name AS full_name, email FROM person;
-- Query of birthday
SELECT * FROM person WHERE date_of_birth = DATE '2004-02-15';
SELECT * FROM person WHERE EXTRACT(YEAR FROM date_of_birth) = 2004;
SELECT * FROM person WHERE EXTRACT(MONTH FROM date_of_birth) = 2;
SELECT * FROM person WHERE EXTRACT(DAY FROM date_of_birth) = 15;
SELECT * FROM person
WHERE date_of_birth BETWEEN DATE '2000-01-01' AND DATE '2005-12-31';
--Kiểm tra rỗng
SELECT * FROM person WHERE email IS NULL;
SELECT * FROM person WHERE email IS NOT NULL;
-- Lệnh hỗ trợ
\dt
\d person
SELECT current_database();
-- Kiểm tra kết nối
SELECT 1;
-- Các câu lệnh khác
SELECT version();
SELECT NOW();
SELECT CURRENT_DATE;
SELECT CURRENT_TIME();
SELECT CURRENT_TIMESTAMP;
