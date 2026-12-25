-- University of Essex Online
-- Module: Deciphering Big Data
-- Unit 7: Relational Database Build
-- Purpose: Create normalised database tables

BEGIN;

-- Table 1: Students

CREATE TABLE students (
    student_number INTEGER PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    exam_score INTEGER NOT NULL
        CHECK (exam_score BETWEEN 0 AND 100),
    support BOOLEAN NOT NULL,
    date_of_birth DATE NOT NULL
);

-- Table 2: Teachers

CREATE TABLE teachers (
    teacher_id VARCHAR(10) PRIMARY KEY,
    teacher_name VARCHAR(100) NOT NULL
);

-- Table 3: Courses

CREATE TABLE courses (
    course_id VARCHAR(10) PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL UNIQUE,
    teacher_id VARCHAR(10) NOT NULL,

    CONSTRAINT fk_course_teacher
        FOREIGN KEY (teacher_id)
        REFERENCES teachers(teacher_id)
);

-- Table 4: Exam Boards

CREATE TABLE exam_boards (
    exam_board_id VARCHAR(10) PRIMARY KEY,
    exam_board_name VARCHAR(100) NOT NULL UNIQUE
);

-- Table 5: Enrolments

CREATE TABLE enrolments (
    student_number INTEGER NOT NULL,
    course_id VARCHAR(10) NOT NULL,
    exam_board_id VARCHAR(10) NOT NULL,

    CONSTRAINT pk_enrolments
        PRIMARY KEY (student_number, course_id),

    CONSTRAINT fk_enrolment_student
        FOREIGN KEY (student_number)
        REFERENCES students(student_number),

    CONSTRAINT fk_enrolment_course
        FOREIGN KEY (course_id)
        REFERENCES courses(course_id),

    CONSTRAINT fk_enrolment_exam_board
        FOREIGN KEY (exam_board_id)
        REFERENCES exam_boards(exam_board_id)
);

COMMIT;