# Unit 5 – Data Cleaning and Automation

## Module Information

- **University:** University of Essex Online
- **Programme:** MSc Data Science
- **Module:** Deciphering Big Data
- **Unit:** Unit 5 – Data Cleaning and Automation
- **Student:** Kgwerano Chula
- **Programming Language:** Python
- **Development Environment:** Visual Studio Code

## 1. Introduction

This unit explored the principles of automated data cleaning, transformation and validation within data management workflows.

The practical activity investigated historical Ebola outbreak data from 2014 to 2016. Python was employed to develop a reproducible data processing workflow incorporating data quality assessment, automated transformation, exploratory analysis and visualisation.

## 2. Learning Objectives

- Investigate the structure and quality of real-world datasets.
- Identify missing, duplicate and potentially invalid observations.
- Implement automated data cleaning and transformation.
- Evaluate data consistency and integrity.
- Develop reproducible Python scripts.
- Communicate analytical findings through visualisation.
- Critically evaluate the limitations of automated data processing.

## 3. Dataset Description

The selected dataset contains historical epidemiological observations associated with the Ebola outbreak between 2014 and 2016.

### Dataset Source

- GitHub repository:
  https://github.com/imdevskp/ebola_outbreak_dataset

- Humanitarian Data Exchange:
  https://data.humdata.org/dataset/ebola-cases-2014

- World Health Organization:
  https://apps.who.int/gho/data/node.ebola-sitrep

The GitHub repository identifies HDX and WHO as its underlying sources. Independent verification of the dataset provenance and redistribution permissions remains necessary.

### Dataset Characteristics

| Characteristic | Result |
|---|---:|
| Original observations | 17,585 |
| Variables | 4 |
| Unique indicators | 36 |
| Unique country labels | 12 |
| Unique reporting dates | 259 |
| First reporting date | 29 August 2014 |
| Last reporting date | 23 March 2016 |
| Missing values detected | 0 |
| Exact duplicate records | 0 |

### Dataset Variables

| Variable | Description |
|---|---|
| Indicator | Epidemiological reporting indicator |
| Country | Country or reporting entity label |
| Date | Reporting date |
| value | Numerical observation |

## 4. Technologies and Libraries

The following technologies supported the implementation:

- Python 3.12.9
- Pandas
- NumPy
- Matplotlib
- Visual Studio Code
- GitHub

## 5. Initial Data Investigation

The initial investigation examined:

- Dataset dimensions.
- Column names and data types.
- Missing values.
- Duplicate observations.
- Unique categorical values.
- Numerical summary statistics.
- Country reporting labels.

Although no missing values or exact duplicates were identified, inconsistencies in country labels and date representation required further investigation.

## 6. Automated Data Cleaning and Transformation

The automated cleaning workflow incorporated:

1. Dataset ingestion.
2. Standardisation of column names.
3. Conversion of reporting dates into datetime format.
4. Numerical data validation.
5. Identification of invalid observations.
6. Duplicate record detection.
7. Investigation of inconsistent country labels.
8. Identification of potentially conflicting observations.
9. Generation of data quality reports.
10. Export of the processed dataset.

### Data Quality Assessment

| Quality Metric | Result |
|---|---:|
| Original records | 17,585 |
| Cleaned records | 17,585 |
| Invalid records removed | 0 |
| Duplicate records removed | 0 |
| Remaining missing values | 0 |
| Remaining exact duplicates | 0 |
| Numbered country label records | 546 |
| Potentially conflicting records detected | 0 |
| Record retention | 100% |

The labels "Liberia 2" and "Guinea 2" accounted for 536 and 10 observations, respectively.

These labels were retained and flagged for further investigation rather than automatically merged with their corresponding country names. This precaution reduced the risk of introducing unsupported assumptions or compromising data integrity.

## 7. Automated Processing Workflow

```mermaid
flowchart TD
    A[Raw Ebola Dataset] --> B[Initial Data Investigation]
    B --> C[Data Quality Assessment]
    C --> D[Automated Cleaning and Transformation]
    D --> E[Validation and Exception Reporting]
    E --> F[Cleaned Dataset]
    F --> G[Exploratory Data Analysis]
    G --> H[Visualisations and Analytical Reports]
    H --> I[Critical Evaluation]
```

## 8. Exploratory Data Analysis

The exploratory analysis examined reporting coverage, cumulative Ebola cases and cumulative deaths.

### 8.1 Reporting Coverage

![Reporting Coverage](Output/01_Reporting_Coverage.png)

Reporting coverage varied considerably across country labels. However, the number of reporting records should not be interpreted as a direct measure of disease prevalence because reporting frequency and indicator availability may differ.

### 8.2 Cumulative Ebola Cases

![Cumulative Ebola Cases](Output/02_Cumulative_Ebola_Cases.png)

The cumulative case trends demonstrate substantial growth during late 2014 and early 2015, followed by periods of relative stability.

Sierra Leone recorded the highest cumulative case count among the three selected countries.

### 8.3 Cumulative Ebola Deaths

![Cumulative Ebola Deaths](Output/03_Cumulative_Ebola_Deaths.png)

Liberia recorded the highest cumulative number of reported deaths among the selected countries.

Differences in reported deaths should be interpreted cautiously because reporting practices, case definitions and healthcare conditions may influence the observed patterns.

### 8.4 Latest Reported Cumulative Cases

![Latest Cumulative Cases](Output/04_Latest_Cumulative_Cases.png)

The final reporting date was 23 March 2016.

| Country | Reported Cases | Reported Deaths |
|---|---:|---:|
| Sierra Leone | 14,122 | 3,955 |
| Liberia | 10,666 | 4,806 |
| Guinea | 3,804 | 2,536 |
| **Total** | **28,592** | **11,297** |

These figures represent the selected cumulative indicators within the analysed dataset rather than independently verified final outbreak totals.

## 9. Critical Evaluation

Although automated data cleaning improves consistency, efficiency and reproducibility, its effectiveness remains dependent on the quality of the underlying data and the appropriateness of transformation rules.

The absence of missing values and exact duplicates does not necessarily establish that a dataset is accurate, complete or representative.

Furthermore, temporary reductions in cumulative observations may reflect retrospective corrections, reporting inconsistencies or changes in case classification. Such observations should not be automatically removed without appropriate contextual investigation.

The retention of numbered country labels demonstrates the importance of balancing automation with informed human judgement.

Additionally, cumulative observations must not be summed across reporting dates because this would introduce double counting and distort epidemiological conclusions.

## 10. Application to Professional Practice

The principles examined within this unit are directly applicable to enterprise data management and engineering consulting environments.

Organisations frequently integrate information from enterprise resource planning systems, financial platforms, operational databases and external sources.

Automated data quality assessment can support:

- Financial reconciliation.
- Project performance monitoring.
- Enterprise data integration.
- Revenue forecasting.
- Business intelligence reporting.
- Machine learning data preparation.
- Exception identification and reporting.

Nevertheless, automated processes should incorporate validation controls, documented transformation rules and human oversight to maintain analytical reliability.

## 11. Reproducing the Analysis

Install the required Python libraries:

```bash
python -m pip install pandas numpy matplotlib
```

Obtain the original dataset from the identified source and place it in the Data directory as:

```text
Data/ebola_2014_2016_raw.csv
```

Execute the automated cleaning script from the Unit 5 directory:

```bash
python Code/ebola_data_cleaning.py
```

Execute the exploratory analysis script:

```bash
python Code/ebola_data_analysis.py
```

The processed datasets, quality reports and visualisations are generated in the Output directory.

## 12. Portfolio Evidence

The portfolio is intended to include:

- Python source code.
- Initial data investigation evidence.
- Automated data cleaning evidence.
- Final data quality assessment.
- Exploratory data analysis results.
- Generated visualisations.
- Academic assessment report.

The assessment report is available here once uploaded:

[Unit 5 – Ebola Data Cleaning and Automation Assessment](Unit_5_Ebola_Assessment.pdf)

## 13. Critical Reflection

This activity strengthened my understanding of the relationship between data quality, automation and analytical reliability.

In particular, the investigation demonstrated that data cleaning extends beyond removing missing values and duplicate records. It also requires contextual understanding, validation and critical evaluation of potentially inconsistent observations.

Furthermore, developing separate cleaning and analytical scripts reinforced the importance of modular programming, reproducibility and maintainability.

From a professional perspective, these principles provide a foundation for developing scalable and reliable enterprise data processing solutions.

## 14. Conclusion

The practical activity successfully demonstrated an automated data processing workflow using Python.

All 17,585 original observations were retained following the implemented validation checks, while potential country-label inconsistencies were documented for further investigation.

The resulting analysis illustrates how automated processing and critical evaluation can collectively support responsible data management and informed decision-making.

## 15. References and Data Sources

- Humanitarian Data Exchange (n.d.) *Ebola Cases 2014*. Available at: https://data.humdata.org/dataset/ebola-cases-2014

- World Health Organization (n.d.) *Ebola Situation Reports*. Available at: https://apps.who.int/gho/data/node.ebola-sitrep

- imdevskp (n.d.) *Ebola Outbreak Dataset*. Available at: https://github.com/imdevskp/ebola_outbreak_dataset

- Pandas Development Team (n.d.) *Pandas Documentation*. Available at: https://pandas.pydata.org/docs/

- Matplotlib Development Team (n.d.) *Matplotlib Documentation*. Available at: https://matplotlib.org/stable/

---

**University of Essex Online | MSc Data Science | Deciphering Big Data | Unit 5**
