-- University of Essex Online
-- Module: Deciphering Big Data
-- Unit 7: Relational Database Build
-- Purpose: Verify database record counts

SELECT
    table_name,
    expected_records,
    actual_records,
    CASE
        WHEN expected_records = actual_records THEN 'PASS'
        ELSE 'FAIL'
    END AS validation_status
FROM (
    SELECT
        'Students' AS table_name,
        5 AS expected_records,
        COUNT(*) AS actual_records
    FROM students

    UNION ALL

    SELECT 'Teachers', 5, COUNT(*)
    FROM teachers

    UNION ALL

    SELECT 'Courses', 5, COUNT(*)
    FROM courses

    UNION ALL

    SELECT 'Exam Boards', 5, COUNT(*)
    FROM exam_boards

    UNION ALL

    SELECT 'Enrolments', 15, COUNT(*)
    FROM enrolments
) AS validation_results;