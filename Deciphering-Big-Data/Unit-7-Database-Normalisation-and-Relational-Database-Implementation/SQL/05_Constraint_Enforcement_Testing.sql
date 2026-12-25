-- Unit 7: Data Build Task
-- Database Constraint Enforcement Testing

BEGIN;

CREATE TEMP TABLE constraint_test_results (
    test_name VARCHAR(150),
    expected_result VARCHAR(100),
    actual_result VARCHAR(100),
    validation_status VARCHAR(10)
);

DO $$
DECLARE
    test_record RECORD;
    actual_state TEXT;
BEGIN
    FOR test_record IN
        SELECT *
        FROM (
            VALUES

            (1, 'Invalid student reference',
             'INSERT INTO enrolments VALUES
             (9999, ''C001'', ''EB001'')',
             '23503'),

            (2, 'Invalid course reference',
             'INSERT INTO enrolments VALUES
             (1001, ''C999'', ''EB001'')',
             '23503'),

            (3, 'Invalid exam board reference',
             'INSERT INTO enrolments VALUES
             (1001, ''C004'', ''EB999'')',
             '23503'),

            (4, 'Invalid teacher reference',
             'INSERT INTO courses VALUES
             (''C999'', ''Test Course'', ''T999'')',
             '23503'),

            (5, 'Duplicate student primary key',
             'INSERT INTO students VALUES
             (1001, ''Test Student'', 75,
             FALSE, ''2000-01-01'')',
             '23505'),

            (6, 'Duplicate composite primary key',
             'INSERT INTO enrolments VALUES
             (1001, ''C001'', ''EB001'')',
             '23505'),

            (7, 'Invalid examination score',
             'INSERT INTO students VALUES
             (9999, ''Test Student'', 150,
             FALSE, ''2000-01-01'')',
             '23514'),

            (8, 'Delete referenced student',
             'DELETE FROM students
             WHERE student_number = 1001',
             '23503')

        ) AS tests (
            test_id,
            test_name,
            test_sql,
            expected_state
        )
        ORDER BY test_id

    LOOP
        BEGIN
            EXECUTE test_record.test_sql;

            RAISE EXCEPTION
                'Invalid operation was accepted'
                USING ERRCODE = 'P0001';

        EXCEPTION
            WHEN OTHERS THEN

                GET STACKED DIAGNOSTICS
                    actual_state = RETURNED_SQLSTATE;

                INSERT INTO constraint_test_results
                VALUES (
                    test_record.test_name,
                    'Operation rejected',
                    CASE
                        WHEN actual_state =
                             test_record.expected_state
                        THEN 'Operation rejected'
                        WHEN actual_state = 'P0001'
                        THEN 'Operation accepted'
                        ELSE 'Unexpected error: '
                             || actual_state
                    END,
                    CASE
                        WHEN actual_state =
                             test_record.expected_state
                        THEN 'PASS'
                        ELSE 'FAIL'
                    END
                );
        END;
    END LOOP;
END $$;

SELECT *
FROM constraint_test_results;
ROLLBACK;