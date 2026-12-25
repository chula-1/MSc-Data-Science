# Unit 7 – Database Normalisation and Relational Database Implementation

## Module Information

- **University:** University of Essex Online
- **Programme:** MSc Data Science
- **Module:** Deciphering Big Data
- **Unit:** Unit 7 – Database Normalisation and Relational Database Implementation
- **Student:** Kgwerano Chula
- **Technology:** PostgreSQL 19 and pgAdmin 4

---

## 1. Introduction

This practical activity explores the transformation of educational records into a relational database designed to reduce redundancy, minimise modification anomalies and maintain data integrity.

PostgreSQL was used to implement the normalised schema, while pgAdmin 4 supported database administration, SQL execution and visualisation of entity relationships.

The implementation was evaluated through record-count validation, referential integrity checks, constraint enforcement tests and transaction rollback.

## 2. Learning Objectives

- Apply relational database normalisation from Unnormalised Form (UNF) to Third Normal Form (3NF).
- Implement linked tables using primary, composite and foreign keys.
- Understand functional dependencies within relational databases.
- Evaluate entity, domain and referential integrity through practical SQL tests.
- Demonstrate transaction management and rollback mechanisms.
- Document a reproducible database implementation and critically evaluate its limitations.

## 3. Dataset Description

The educational dataset represents students, courses, teachers, examination boards and enrolments.

Five student records are associated with fifteen student-course enrolments. The implemented database contains 35 rows across five relational tables.

This represents the total number of relational rows rather than 35 distinct students or original observations.

## 4. Database Normalisation

Normalisation organises relations according to their dependencies to reduce unnecessary duplication and insertion, update and deletion anomalies (Elmasri and Navathe, 2016).

### 4.1. Normalisation Process

| Stage | Transformation |
|---|---|
| Unnormalised Form (UNF) | Conceptually represent educational records containing repeating course, teacher and examination board information. |
| First Normal Form (1NF) | Represent each student-course combination as a separate row containing atomic attributes. |
| Second Normal Form (2NF) | Separate student-level and course-level attributes that depend on only part of the composite student-course key. |
| Third Normal Form (3NF) | Separate teacher and examination board descriptions into independent relations, removing transitive dependencies under the stated business rules. |

### 4.2. Functional Dependencies

The following functional dependencies informed the relational database design:

- `student_number → student_name, exam_score, support, date_of_birth`
- `teacher_id → teacher_name`
- `course_id → course_name, teacher_id`
- `exam_board_id → exam_board_name`
- `(student_number, course_id) → exam_board_id`

Course names and examination board names are also unique and non-null in the implementation, making them alternate candidate keys in their respective relations.

Under these dependencies, each implemented relation satisfies Third Normal Form (3NF). However, this conclusion depends on the assumed business rules rather than the observed sample alone.

## 5. Database Design Assumptions

The relational database was implemented according to the following assumptions:

- Each student has a unique student number and one student-level examination score.
- Each course has one assigned teacher.
- A teacher may be associated with multiple courses.
- Each student may enrol in multiple courses.
- Each course may have multiple students.
- Each student-course combination occurs at most once and has one examination board.
- An examination board may serve multiple enrolments.
- Mathematics is associated with both EdExcel and AQA in the inserted data; therefore, the examination board is not determined by course alone.
- Examination scores must be integers between 0 and 100 inclusive.
- All implemented attributes are mandatory.
- Course names and examination board names must be unique.

## 6. Data Dictionary

PK = Primary Key  
FK = Foreign Key  
UQ = Unique Constraint

All implemented attributes are non-null.

| Table | Attribute | PostgreSQL Type | Constraint / Purpose |
|---|---|---|---|
| students | student_number | INTEGER | PK; student identifier |
| students | student_name | VARCHAR(100) | Student name |
| students | exam_score | INTEGER | CHECK (0–100) |
| students | support | BOOLEAN | Support indicator |
| students | date_of_birth | DATE | Date of birth |
| teachers | teacher_id | VARCHAR(10) | PK; teacher identifier |
| teachers | teacher_name | VARCHAR(100) | Teacher name |
| courses | course_id | VARCHAR(10) | PK; course identifier |
| courses | course_name | VARCHAR(100) | UQ; course name |
| courses | teacher_id | VARCHAR(10) | FK → teachers |
| exam_boards | exam_board_id | VARCHAR(10) | PK; examination board identifier |
| exam_boards | exam_board_name | VARCHAR(100) | UQ; examination board name |
| enrolments | student_number | INTEGER | Composite PK component; FK → students |
| enrolments | course_id | VARCHAR(10) | Composite PK component; FK → courses |
| enrolments | exam_board_id | VARCHAR(10) | FK → exam_boards |

## 7. Database Implementation

The database `unit7_normalisation_db` was implemented using PostgreSQL 19 and pgAdmin 4.

Parent tables were populated before dependent tables to satisfy foreign key constraints. Primary keys, foreign keys, unique constraints, NOT NULL constraints and CHECK constraints were incorporated to support data integrity (PostgreSQL Global Development Group, n.d.a).

Explicit transactions were used during table creation and data insertion.

### 7.1. Technologies Used

| Technology | Purpose |
|---|---|
| PostgreSQL 19 | Relational database management |
| pgAdmin 4 | Database administration and SQL execution |
| SQL | Database creation, manipulation and validation |
| pgAdmin ERD Tool | Entity relationship visualisation |
| GitHub | E-portfolio documentation and version control |
| Markdown | Technical and academic documentation |

### 7.2. SQL Implementation Scripts

| Script | Purpose |
|---|---|
| [01_Create_Tables.sql](SQL/01_Create_Tables.sql) | Create five linked tables and integrity constraints |
| [02_Insert_Data.sql](SQL/02_Insert_Data.sql) | Populate the relational database |
| [03_Verify_Record_Counts.sql](SQL/03_Verify_Record_Counts.sql) | Compare expected and actual record counts |
| [04_Referential_Integrity_Validation.sql](SQL/04_Referential_Integrity_Validation.sql) | Detect orphaned records |
| [05_Constraint_Enforcement_Testing.sql](SQL/05_Constraint_Enforcement_Testing.sql) | Test rejection of invalid operations and roll back the testing transaction |

### 7.3. Reproduction Instructions

To reproduce the database implementation:

1. Open PostgreSQL using pgAdmin 4.
2. Create a fresh database named `unit7_normalisation_db`.
3. Open the Query Tool.
4. Execute `01_Create_Tables.sql`.
5. Execute `02_Insert_Data.sql`.
6. Execute `03_Verify_Record_Counts.sql`.
7. Execute `04_Referential_Integrity_Validation.sql`.
8. Execute the testing statements in `05_Constraint_Enforcement_Testing.sql` before the final `ROLLBACK;` statement.
9. Capture the constraint enforcement results.
10. Execute `ROLLBACK;` in the same Query Tool session.
11. Repeat `03_Verify_Record_Counts.sql` to verify the post-rollback record counts.

The creation and insertion scripts are intended for a fresh database and should not be repeatedly executed against an already populated schema.

## 8. Entity Relationship Diagram

The entity relationship diagram illustrates the structure of the normalised database and the relationships between its five entities.

![Entity Relationship Diagram](Results/02_Entity_Relationship_Diagram.png)

**Figure 1: Entity relationship diagram generated using pgAdmin 4.**

The enrolments table resolves the many-to-many relationship between students and courses.

Teachers have a one-to-many relationship with courses, while examination boards have a one-to-many relationship with enrolments.

The composite primary key prevents duplicate student-course combinations.

[Download the editable pgAdmin entity relationship diagram](Results/02_Entity_Relationship_Diagram_Editable.pgerd)

## 9. Record Count Validation

Record-count validation was conducted to establish whether the expected number of records had been successfully inserted into each relational table.

| Table | Expected Records | Actual Records | Validation Status |
|---|---:|---:|---|
| Students | 5 | 5 | PASS |
| Teachers | 5 | 5 | PASS |
| Courses | 5 | 5 | PASS |
| Examination Boards | 5 | 5 | PASS |
| Enrolments | 15 | 15 | PASS |
| **Total** | **35** | **35** | **PASS** |

All five checks passed, demonstrating agreement between expected and observed table populations.

However, matching record counts alone cannot establish attribute-level accuracy.

![Record Count Validation](Results/01_Record_Count_Validation.png)

**Figure 2: Successful record-count validation across all five relational tables.**

## 10. Referential Integrity Validation

Referential integrity validation was performed using LEFT JOIN queries to identify records without corresponding parent entities.

| Relationship | Orphaned Records | Validation Status |
|---|---:|---|
| Enrolments → Students | 0 | PASS |
| Enrolments → Courses | 0 | PASS |
| Courses → Teachers | 0 | PASS |
| Enrolments → Examination Boards | 0 | PASS |

No orphaned records were detected across the four tested relationships.

These findings demonstrate consistency between the existing foreign key values and their corresponding parent records.

![Referential Integrity Validation](Results/03_Referential_Integrity_Validation.png)

**Figure 3: Referential integrity validation demonstrating zero orphaned records.**

## 11. Constraint Enforcement Testing

Negative testing was conducted to evaluate whether PostgreSQL rejected operations that violated the implemented database constraints.

| Test | Expected Outcome | Observed Outcome | Status |
|---|---|---|---|
| Invalid student reference | Rejected | Rejected | PASS |
| Invalid course reference | Rejected | Rejected | PASS |
| Invalid examination board reference | Rejected | Rejected | PASS |
| Invalid teacher reference | Rejected | Rejected | PASS |
| Duplicate student primary key | Rejected | Rejected | PASS |
| Duplicate composite primary key | Rejected | Rejected | PASS |
| Invalid examination score | Rejected | Rejected | PASS |
| Delete referenced student | Rejected | Rejected | PASS |

All eight constraint enforcement tests passed.

The findings provide practical evidence of entity, domain and referential integrity enforcement for the tested cases, rather than exhaustive proof of every possible database operation.

![Constraint Enforcement Testing](Results/04_Constraint_Enforcement_Testing.png)

**Figure 4: Successful rejection of eight invalid database operations.**

## 12. Transaction Management

Transaction management was incorporated to prevent testing operations from permanently modifying the database.

PostgreSQL transactions allow related database operations to be grouped into a single unit of work, while rollback enables uncommitted changes to be discarded (PostgreSQL Global Development Group, n.d.b).

The testing transaction was concluded using the following SQL statement:

`ROLLBACK;`

![Transaction Rollback](Results/05_Transaction_Rollback.png)

**Figure 5: Successful execution of the transaction rollback.**

### 12.1. Post-Rollback Validation

Following the rollback, record-count validation was repeated.

| Table | Expected Records | Post-Rollback Records | Status |
|---|---:|---:|---|
| Students | 5 | 5 | PASS |
| Teachers | 5 | 5 | PASS |
| Courses | 5 | 5 | PASS |
| Examination Boards | 5 | 5 | PASS |
| Enrolments | 15 | 15 | PASS |
| **Total** | **35** | **35** | **PASS** |

All five permanent tables retained their expected populations.

![Post-Rollback Validation](Results/06_Post_Rollback_Validation.png)

**Figure 6: Post-rollback validation confirming unchanged record counts.**

Although the findings demonstrate preservation of record counts following testing, a complete before-and-after data comparison would provide stronger evidence of attribute-level preservation.

## 13. Summary of Technical Results

| Validation Metric | Result |
|---|---:|
| Relational tables implemented | 5 |
| Student records | 5 |
| Teacher records | 5 |
| Course records | 5 |
| Examination board records | 5 |
| Enrolment records | 15 |
| Total relational rows | 35 |
| Record-count checks passed | 5/5 |
| Referential integrity checks passed | 4/4 |
| Constraint enforcement tests passed | 8/8 |
| Initial validation checks passed | 17/17 |
| Initial validation success rate | 100% |
| Orphaned records detected | 0 |
| Post-rollback record-count checks passed | 5/5 |
| SQL implementation scripts | 5 |

The 100% validation success rate applies specifically to the executed initial validation checks and should not be interpreted as evidence that every possible database operation has been tested.

## 14. Critical Reflection

This activity strengthened my understanding of how relational database normalisation and database constraints complement one another.

Although separating entities reduces redundancy, the resulting schema still requires explicit constraints and appropriate validation to maintain consistency. Negative testing is particularly valuable because the absence of orphaned records does not independently demonstrate that invalid future operations will be rejected.

Furthermore, implementing primary, foreign and composite keys demonstrated how relationships can be maintained systematically rather than relying exclusively on manual data validation.

Nevertheless, the schema is dependent on its business assumptions. Storing examination scores at student level is appropriate only when the score represents a student-level measure. Course-specific assessments would require a different structure.

Similarly, team teaching would require an additional course-teacher association, while repeated enrolments could require an academic period or attempt identifier. The unique course-name constraint may also be overly restrictive within a larger educational institution.

The relatively small dataset does not establish scalability or query performance. Future evaluation could incorporate larger datasets, execution plans, workload-specific indexes, additional tests for null and unique constraints, and complete before-and-after data comparisons.

Access controls and appropriate protection of student information would also be necessary in a production environment.

Overall, the activity demonstrated that effective database design requires not only theoretical normalisation but also practical implementation, systematic validation and critical evaluation of underlying assumptions.

## 15. Conclusion

The educational dataset was successfully implemented as five linked relational tables containing 35 rows.

All 17 initial validation checks passed, comprising five record-count checks, four referential integrity checks and eight constraint enforcement tests. Post-rollback record counts also matched expectations.

The findings support the suitability of the relational database design for the stated requirements while highlighting the importance of explicit business rules, reproducible testing and ongoing evaluation.

The practical implementation demonstrates the application of relational database normalisation, SQL programming, data integrity enforcement and transaction management within a structured database environment.

## 16. References

Elmasri, R. and Navathe, S.B. (2016) *Fundamentals of Database Systems*. 7th edn. Pearson.

PostgreSQL Global Development Group (n.d.a) *Constraints*. Available at: https://www.postgresql.org/docs/current/ddl-constraints.html

PostgreSQL Global Development Group (n.d.b) *Transactions*. Available at: https://www.postgresql.org/docs/current/tutorial-transactions.html

## 17. Supporting Evidence

### Source Data

- [Source dataset](Data/)

### SQL Scripts

- [Create Tables](SQL/01_Create_Tables.sql)
- [Insert Data](SQL/02_Insert_Data.sql)
- [Verify Record Counts](SQL/03_Verify_Record_Counts.sql)
- [Referential Integrity Validation](SQL/04_Referential_Integrity_Validation.sql)
- [Constraint Enforcement Testing](SQL/05_Constraint_Enforcement_Testing.sql)

### Technical Results

- [Record Count Validation](Results/01_Record_Count_Validation.png)
- [Entity Relationship Diagram](Results/02_Entity_Relationship_Diagram.png)
- [Editable Entity Relationship Diagram](Results/02_Entity_Relationship_Diagram_Editable.pgerd)
- [Referential Integrity Validation](Results/03_Referential_Integrity_Validation.png)
- [Constraint Enforcement Testing](Results/04_Constraint_Enforcement_Testing.png)
- [Transaction Rollback](Results/05_Transaction_Rollback.png)
- [Post-Rollback Validation](Results/06_Post_Rollback_Validation.png)

## 18. E-Portfolio Navigation

- [Return to Deciphering Big Data](../README.md)
- [Return to MSc Data Science E-Portfolio](../../README.md)

---

**End of Unit 7 – Database Normalisation and Relational Database Implementation**
