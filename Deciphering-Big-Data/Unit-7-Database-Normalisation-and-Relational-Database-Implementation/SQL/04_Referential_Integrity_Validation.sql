-- Unit 7: Data Build Task
-- Referential Integrity Validation
-- Purpose: Identify orphaned foreign key references

SELECT
    relationship,
    orphaned_records,
    CASE
        WHEN orphaned_records = 0 THEN 'PASS'
        ELSE 'FAIL'
    END AS validation_status
FROM (

    SELECT
        'Enrolments -> Students' AS relationship,
        COUNT(*) AS orphaned_records
    FROM enrolments e
    LEFT JOIN students s
        ON e.student_number = s.student_number
    WHERE s.student_number IS NULL

    UNION ALL

    SELECT
        'Enrolments -> Courses',
        COUNT(*)
    FROM enrolments e
    LEFT JOIN courses c
        ON e.course_id = c.course_id
    WHERE c.course_id IS NULL

    UNION ALL

    SELECT
        'Courses -> Teachers',
        COUNT(*)
    FROM courses c
    LEFT JOIN teachers t
        ON c.teacher_id = t.teacher_id
    WHERE t.teacher_id IS NULL

    UNION ALL

    SELECT
        'Enrolments -> Exam Boards',
        COUNT(*)
    FROM enrolments e
    LEFT JOIN exam_boards eb
        ON e.exam_board_id = eb.exam_board_id
    WHERE eb.exam_board_id IS NULL

) AS integrity_results;