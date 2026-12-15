-- Ten SQL Queries for Student Course Management Database (Task 15)

-- Query 1: SELECT all students
SELECT student_id, student_name, department, year
FROM Students
ORDER BY student_id;

-- Query 2: Find students from a particular department ('Computer Science')
-- (Parameterized in database.py using ? placeholder)
SELECT student_id, student_name, department, year
FROM Students
WHERE department = 'Computer Science'
ORDER BY student_id;

-- Query 3: Filter students using WHERE (year >= 3)
-- (Parameterized in database.py using ? placeholder)
SELECT student_id, student_name, department, year
FROM Students
WHERE year >= 3
ORDER BY student_id;

-- Query 4: Sort students using ORDER BY (year DESC, student_name ASC)
SELECT student_id, student_name, department, year
FROM Students
ORDER BY year DESC, student_name ASC;

-- Query 5: Count the total number of students
SELECT COUNT(*) AS total_students
FROM Students;

-- Query 6: Join Students and Enrollments
SELECT s.student_id, s.student_name, e.course_id, e.marks
FROM Students s
INNER JOIN Enrollments e ON s.student_id = e.student_id
ORDER BY e.enrollment_id;

-- Query 7: Join Students, Courses, and Enrollments
SELECT s.student_name, s.department, c.course_name, c.credits, e.marks
FROM Enrollments e
INNER JOIN Students s ON e.student_id = s.student_id
INNER JOIN Courses c ON e.course_id = c.course_id
ORDER BY e.enrollment_id;

-- Query 8: Calculate average marks for each course
SELECT c.course_id, c.course_name, ROUND(AVG(e.marks), 2) AS avg_marks
FROM Courses c
INNER JOIN Enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY c.course_id;

-- Query 9: Find students whose marks are above the overall average
SELECT s.student_id, s.student_name, c.course_name, e.marks
FROM Enrollments e
INNER JOIN Students s ON e.student_id = s.student_id
INNER JOIN Courses c ON e.course_id = c.course_id
WHERE e.marks > (SELECT AVG(marks) FROM Enrollments)
ORDER BY e.marks DESC, s.student_id ASC;

-- Query 10: Find the course with the highest average marks using GROUP BY and sorting
SELECT c.course_id, c.course_name, ROUND(AVG(e.marks), 2) AS avg_marks
FROM Courses c
INNER JOIN Enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY avg_marks DESC
LIMIT 1;
