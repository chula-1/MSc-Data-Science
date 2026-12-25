-- University of Essex Online
-- Module: Deciphering Big Data
-- Unit 7: Relational Database Build
-- Purpose: Populate normalised database tables

BEGIN;

-- Table 1: Students

INSERT INTO students
(student_number, student_name, exam_score, support, date_of_birth)
VALUES
(1001, 'Bob Baker', 78, FALSE, '2001-08-25'),
(1002, 'Sally Davies', 55, TRUE, '1999-10-02'),
(1003, 'Mark Hanmill', 90, FALSE, '1995-06-05'),
(1004, 'Anas Ali', 70, FALSE, '1980-08-03'),
(1005, 'Cheuk Yin', 45, TRUE, '2002-05-01');


-- Table 2: Teachers

INSERT INTO teachers
(teacher_id, teacher_name)
VALUES
('T001', 'Mr Jones'),
('T002', 'Ms Parker'),
('T003', 'Mr Peters'),
('T004', 'Mrs Patel'),
('T005', 'Ms Daniels');


-- Table 3: Courses

INSERT INTO courses
(course_id, course_name, teacher_id)
VALUES
('C001', 'Computer Science', 'T001'),
('C002', 'Maths', 'T002'),
('C003', 'Physics', 'T003'),
('C004', 'Biology', 'T004'),
('C005', 'Music', 'T005');


-- Table 4: Exam Boards

INSERT INTO exam_boards
(exam_board_id, exam_board_name)
VALUES
('EB001', 'BCS'),
('EB002', 'EdExcel'),
('EB003', 'OCR'),
('EB004', 'AQA'),
('EB005', 'WJEC');


-- Table 5: Enrolments

INSERT INTO enrolments
(student_number, course_id, exam_board_id)
VALUES
(1001, 'C001', 'EB001'),
(1001, 'C002', 'EB002'),
(1001, 'C003', 'EB003'),

(1002, 'C002', 'EB004'),
(1002, 'C004', 'EB005'),
(1002, 'C005', 'EB004'),

(1003, 'C001', 'EB001'),
(1003, 'C002', 'EB002'),
(1003, 'C003', 'EB003'),

(1004, 'C002', 'EB004'),
(1004, 'C003', 'EB003'),
(1004, 'C004', 'EB005'),

(1005, 'C001', 'EB001'),
(1005, 'C002', 'EB002'),
(1005, 'C005', 'EB004');

COMMIT;