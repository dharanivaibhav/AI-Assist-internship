-- Fictional sample data for Student Course Management Database (Task 15)

INSERT INTO Students (student_id, student_name, department, year) VALUES
    (1, 'Aarav Patel', 'Computer Science', 3),
    (2, 'Meera Nair', 'Computer Science', 2),
    (3, 'Rohan Verma', 'Data Science', 3),
    (4, 'Ananya Iyer', 'Electronics', 4),
    (5, 'Kabir Singh', 'Data Science', 1);

INSERT INTO Courses (course_id, course_name, credits) VALUES
    (101, 'Database Systems', 4),
    (102, 'Python Programming', 3),
    (103, 'Computer Networks', 4);

INSERT INTO Enrollments (enrollment_id, student_id, course_id, marks) VALUES
    (1, 1, 101, 88),
    (2, 1, 102, 92),
    (3, 2, 101, 76),
    (4, 2, 103, 84),
    (5, 3, 102, 95),
    (6, 3, 101, 81),
    (7, 4, 103, 70),
    (8, 5, 102, 78);
