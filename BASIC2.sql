-- CREATE DATABASE COLLEGE;
-- CREATE DATABASE PYTHON;
-- DROP DATABASE PYTHON;
-- SHOW DATABASES;
-- USE COLLEGE;
/*
CREATE TABLE students (roll_no INT PRIMARY KEY,
student_name VARCHAR(50),
age INT,
city VARCHAR(50));
SHOW TABLES;
*/
-- CREATE DATABASE PYTHON;
/*PRIMARY
USE PYTHON;
CREATE TABLE module (built_in_module VARCHAR(50) PRIMARY KEY,
user_defined_module VARCHAR(50));
*/
/*
SHOW DATABASES;
USE SCHOOL;
SHOW TABLES;
DESCRIBE students;
-- INSERT INTO students(roll_no,student_name,age,city) VALUES(15,"Aamir",14,"Malegaon")
SELECT * FROM students
*/
/*
USE PYTHON;
SHOW TABLES;
DESCRIBE module;
-- INSERT INTO module(built_in_module,user_defined_module) VALUES("random","mysql")
SELECT * FROM module
*/
-- CREATE DATABASE tuition;

/*
CREATE TABLE student (roll_no INT PRIMARY KEY,
student_name VARCHAR(50),
age INT,
city VARCHAR(50));
*/

-- DESCRIBE student;
-- INSERT INTO student(roll_no,student_name,age,city) VALUES(5,"Shabeeb",12,"Malegaon");
-- SELECT * FROM student
-- SELECT roll_no, student_name FROM student;
-- SELECT *  FROM student;

-- DROP TABLE student;
-- SHOW TABLES;
-- USE college;
-- DROP TABLE students;
-- SHOW TABLES;

USE college;
/*
CREATE TABLE student (roll_no INT PRIMARY KEY,
student_name VARCHAR(50),
age INT,
gender VARCHAR(6),
city VARCHAR(50),
class INT,
percent DECIMAL(10,2));
*/
-- INSERT INTO student(roll_no,student_name,age,gender,city,class,percent) VALUES(15,"Zohan",11,"Male","Pune",5,90.78);
-- SELECT * FROM student

-- SELECT * FROM student WHERE gender="Male" AND percent>75
-- SELECT * FROM student WHERE NOT (percent>75 OR percent<50)

-- SELECT * FROM student ORDER BY student_name desc
-- SELECT * FROM student WHERE gender="Male" ORDER BY student_name ASC
-- SELECT * FROM student WHERE gender="Male" ORDER BY percent DESC
-- SELECT * FROM student WHERE (city="pune" OR city="Mumbai") AND gender="Male" ORDER BY percent DESC

-- SELECT * FROM student WHERE city="Malegaon" ORDER BY percent DESC
-- SELECT * FROM student WHERE percent>75 ORDER BY percent ASC
-- SELECT * FROM student WHERE gender="Female" ORDER BY percent DESC
-- SELECT * FROM student WHERE (city="Malegaon" OR city="Pune") ORDER BY percent ASC
-- SELECT * FROM student WHERE NOT city="Mumbai" ORDER BY age DESC
-- SELECT * FROM student WHERE NOT (percent>75 OR percent<50) ORDER BY percent DESC
-- SELECT * FROM student WHERE NOT percent<75 ORDER BY student_name ASC
SELECT * FROM student ORDER BY student_name ASC