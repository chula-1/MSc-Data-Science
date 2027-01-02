# Unit 9 – Database Management Systems (DBMS) and Models

## Module Information

- **University:** University of Essex Online
- **Programme:** MSc Data Science
- **Module:** Deciphering Big Data
- **Unit:** Unit 9
- **Student:** Kgwerano Chula

---

## 1. Introduction

This unit explored the concepts, principles and architectural
considerations underpinning Database Management Systems (DBMS),
with particular emphasis on their application within contemporary
big data environments.

The learning activities examined relational and non-relational
database models, distributed data processing, data storage
architectures and information security considerations.

Furthermore, the unit extended the regulatory concepts introduced
in Unit 8 by examining how data protection and information security
principles can be incorporated into database architectures and
distributed analytical workflows.

---

## 2. Learning Objectives

The principal learning objectives of this unit included:

- Understanding the concepts and theories underpinning database
  management systems.
- Evaluating the strengths and limitations of different database
  models.
- Examining database architectures within different application
  environments.
- Understanding the components of modern big data architectures.
- Evaluating database security and information governance
  considerations.
- Examining the relationship between regulatory compliance and
  technical database design.
- Developing critical analytical skills through collaborative
  academic discussions.

---

## 3. Database Management Systems and Models

Database management systems provide mechanisms for storing,
organising, retrieving and managing information according to
specific organisational and analytical requirements.

Different database models offer distinct advantages and
limitations depending on data characteristics, scalability
requirements and application objectives.

### 3.1 Database Model Comparison

| Database Model | Characteristics | Strengths | Limitations |
|---|---|---|---|
| Flat Files | File-based information storage | Simplicity and accessibility | Limited integrity enforcement and scalability |
| Relational Databases | Structured tables and defined relationships | Data integrity, SQL support and transaction management | Schema rigidity and distributed scaling complexity |
| Non-Relational Databases | Flexible document, key-value or other data models | Schema flexibility and scalability | Consistency and query capabilities vary by implementation |
| Object-Oriented Databases | Storage of objects and associated attributes | Alignment with object-oriented applications | Limited adoption and interoperability |
| Data Warehouses | Integrated analytical data repositories | Historical analysis and business intelligence | Data integration and maintenance complexity |
| Data Lakes | Storage of structured and unstructured information | Flexibility and large-scale storage | Governance and data quality challenges |

The selection of an appropriate database model should therefore
consider data volume, structural complexity, performance,
consistency, security and organisational requirements.

---

## 4. Big Data Architectures

The required reading examined architectural approaches for
managing and processing datasets that exceed the practical
capabilities of conventional data processing environments.

Modern big data architectures may incorporate multiple storage,
processing and analytical components to support scalable
information management (Microsoft, 2025).

### 4.1 Architectural Components

| Component | Purpose |
|---|---|
| Data Sources | Generation and collection of information |
| Data Ingestion | Acquisition of batch or streaming data |
| Data Storage | Persistent storage of raw and processed datasets |
| Batch Processing | Processing accumulated datasets |
| Stream Processing | Processing continuously generated information |
| Analytical Data Store | Providing optimised access to processed data |
| Analytics and Reporting | Supporting analysis and decision-making |
| Orchestration | Coordinating and monitoring processing workflows |
| Security and Governance | Protecting information throughout its lifecycle |

### 4.2 Conceptual Big Data Architecture

```mermaid
flowchart TD
    A[Data Sources] --> B[Data Ingestion]
    B --> C[Data Storage]
    C --> D[Batch Processing]
    B --> E[Stream Processing]
    D --> F[Analytical Data Store]
    E --> F
    F --> G[Analytics and Reporting]

    H[Security and Data Governance] -.-> B
    H -.-> C
    H -.-> D
    H -.-> E
    H -.-> F
    H -.-> G

    I[Workflow Orchestration] -.-> B
    I -.-> D
    I -.-> E
```

### 4.3 Architectural Considerations

The adoption of distributed data architectures introduces several technical and organisational considerations:

- Scalability and processing performance.
- Data consistency and integrity.
- Storage and infrastructure costs.
- Integration between heterogeneous systems.
- Data lineage and traceability.
- Access management and information security.
- Regulatory compliance and organisational accountability.

Although distributed architectures provide opportunities for large-scale analytical processing, their complexity may increase security risks and operational management requirements.

Consequently, information governance should be incorporated throughout the architectural design rather than treated as an independent activity.

---

## 5. Collaborative Discussion 2 – Peer Responses

The collaborative discussion continued the comparative investigation of international data protection frameworks initiated in Unit 8.

Two peer responses were submitted through the University of Essex Online learning platform on 2 January 2027.

### 5.1 Peer Response 1 – GDPR and Eswatini's Data Protection Act

The first response examined the relationship between regulatory compliance, database security and preventative information management practices.

The discussion addressed:

- Data protection by design under GDPR Article 25.
- Data minimisation and information disclosure controls.
- Role-based access control.
- Restricted database views.
- Automated database auditing.
- Security governance across distributed data environments.
- Continuous monitoring and employee awareness.
- Periodic security audits.

The response extended the discussion by considering how technical database safeguards could reduce the likelihood of unauthorised information disclosure.

**Academic submission date:** 2 January 2027

### 5.2 Peer Response 2 – GDPR and Brazil's LGPD

The second response examined regulatory incident notification requirements and the security challenges associated with distributed data processing.

The discussion addressed:

- GDPR Article 33 breach notification requirements.
- Brazil's Resolution CD/ANPD No. 15 of 2024.
- Differences between regulatory reporting deadlines.
- Security risks associated with intermediate datasets.
- Automated data retention policies.
- Centralised access management.
- Data lineage tracking.
- Operational costs and architectural complexity.

The response highlighted the importance of balancing analytical efficiency with information security and regulatory accountability.

**Academic submission date:** 2 January 2027

---

## 6. Academic Submission Evidence

The following evidence documents participation in Collaborative Discussion 2 through the university learning platform.

| Evidence | Submission Date | Supporting Documentation |
|---|---|---|
| Peer Response 1 – GDPR and Eswatini | 2 January 2027 | [View Peer Response 1 Evidence](Evidence/01_Peer_Response_1.png) |
| Peer Response 2 – GDPR and Brazil | 2 January 2027 | [View Peer Response 2 Evidence](Evidence/02_Peer_Response_2.png) |

The supporting screenshots demonstrate the successful submission of both peer responses through the University of Essex Online learning platform.

---

## 7. Knowledge and Competencies Developed

The learning activities supported the development of knowledge and competencies in:

- Database management systems and architectural models.
- Relational and non-relational database evaluation.
- Distributed data storage and processing.
- Big data architectural design.
- Batch and stream processing concepts.
- Database security and access management.
- Data governance and regulatory compliance.
- Information lifecycle management.
- Data lineage and traceability.
- Regulatory incident notification requirements.
- Critical evaluation of technical security safeguards.
- Academic communication and collaborative learning.

---

## 8. Critical Reflection

The learning activities undertaken in Unit 9 strengthened my understanding of the relationship between database architecture, analytical scalability, information security and regulatory compliance.

Previously, my understanding of database management concentrated primarily on relational structures, data integrity and efficient information retrieval. However, examining modern big data architectures highlighted the additional complexities associated with distributed storage, heterogeneous data sources and multiple processing environments.

In particular, the collaborative discussions demonstrated that information security cannot be addressed exclusively at the database level. Distributed analytical environments may generate multiple intermediate datasets, creating additional challenges relating to access management, data retention and information traceability.

Furthermore, examining international regulatory frameworks reinforced the importance of incorporating data protection principles into architectural decisions. Technical safeguards such as role-based access controls, automated auditing and data lineage tracking can support regulatory accountability while reducing unnecessary information exposure.

Nevertheless, implementing these safeguards may introduce additional infrastructure costs and operational complexity. Database architecture decisions must therefore balance performance, scalability, security and organisational requirements.

These considerations are particularly relevant to professional data science environments, where reliable and secure information infrastructure provides an essential foundation for advanced analytics, machine learning and informed decision-making.

Ultimately, the unit reinforced the importance of evaluating database architectures not only according to technical performance but also according to their ability to support responsible and sustainable information management.

---

## 9. References

Autoridade Nacional de Proteção de Dados (ANPD) (2024) *Resolução CD/ANPD No. 15, de 24 de abril de 2024*. Available at: https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024 (Accessed: 2 January 2027).

European Parliament and Council (2016) *General Data Protection Regulation (EU) 2016/679*. Articles 25, 32 and 33.

Microsoft (2025) *Big data architectures*. Available at: https://learn.microsoft.com/en-us/azure/architecture/databases/guide/big-data-architectures (Accessed: 2 January 2027).

---

## 10. Portfolio Status

| Documented Activity | Status |
|---|---|
| Required Reading | Completed |
| Database Models and Architectural Concepts | Documented |
| Big Data Architecture Evaluation | Documented |
| Collaborative Discussion – Peer Response 1 | Submitted |
| Collaborative Discussion – Peer Response 2 | Submitted |
| Academic Submission Evidence | Uploaded and Documented |
| Critical Reflection | Documented |

---

## 11. Author

**Kgwerano Chula**

MSc Data Science

University of Essex Online

---

[Return to Deciphering Big Data Module](../README.md)
