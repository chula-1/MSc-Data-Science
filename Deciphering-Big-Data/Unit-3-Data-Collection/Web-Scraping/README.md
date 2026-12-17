# Practical Activity: Web Scraping

## Overview

This practical activity examines the application of automated data collection techniques through the development of a Python-based web scraping application.

The activity involved extracting relevant information from a publicly accessible Wikipedia web page using the keyword "Data Scientist" and exporting the extracted information into JSON format.

## Objectives

- Develop a Python application for automated information extraction.
- Retrieve and process HTML content from a web-based source.
- Apply keyword-based filtering to identify relevant information.
- Transform extracted information into a reusable semi-structured data format.
- Critically evaluate the reliability and limitations of automated data collection.
- Consider the ethical and legal implications of web scraping.

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Development of the web scraping application |
| Requests | Retrieval of web page content |
| Beautiful Soup | HTML parsing and information extraction |
| JSON | Storage of extracted information |
| Visual Studio Code | Application development and execution |
| GitHub | Version control and portfolio documentation |

## Methodology

The practical implementation followed a systematic data collection process:

1. Identify an appropriate publicly accessible information source.
2. Retrieve the web page using an HTTP request.
3. Parse the HTML content using Beautiful Soup.
4. Identify relevant textual information.
5. Apply keyword-based filtering.
6. Extract five relevant text passages.
7. Export the extracted information into JSON format.
8. Review the generated output.

## Data Collection Workflow

```mermaid
flowchart TD
    A[Public Web Page] --> B[HTTP Request]
    B --> C[HTML Retrieval]
    C --> D[Beautiful Soup Parsing]
    D --> E[Keyword-Based Filtering]
    E --> F[Extract Relevant Information]
    F --> G[JSON Output]
    G --> H[Review and Validation]
```

## Practical Results

The application successfully extracted five relevant text passages associated with the keyword "Data Scientist".

The extracted information was exported into JSON format, demonstrating how unstructured web-based information can be transformed into a reusable semi-structured data format.


### Extraction Summary

| Attribute | Result |
|---|---|
| Data Source | Wikipedia |
| Search Keyword | Data Scientist |
| Extraction Date | 16 December 2026 |
| Collection Method | Automated HTTP request |
| Parsing Method | Beautiful Soup HTML parsing |
| Filtering Method | Case-insensitive keyword matching |
| Total Extracted Passages | 5 |
| Output Format | JSON |
| Execution Status | Successful |

The generated JSON file incorporated both the extracted textual information and associated metadata, including the source URL, search keyword, extraction timestamp and total number of results.

The inclusion of metadata improves data traceability and supports reproducibility, transparency and subsequent validation of the automated data collection process. However, changes to the original web page may affect the results of future executions.


## Reproducing the Practical Activity

The web scraping application can be reproduced within a Python development environment.

### Install Required Dependencies

```bash
pip install requests beautifulsoup4
```

### Execute the Application

```bash
python web_scraper.py
```

The application retrieves the specified web page, extracts paragraphs containing the selected keyword and generates the `data_scientist_results.json` file.

The number and content of extracted passages may vary over time because the original website is subject to continuous modification.


## Portfolio Evidence

The following technical and academic artefacts provide supporting evidence of the practical implementation, extraction results, reproducibility and collaborative learning undertaken during this activity.

| Evidence | Description |
|---|---|
| [Python Source Code](web_scraper.py) | Python application developed for automated web-based information extraction. |
| [JSON Results](data_scientist_results.json) | Original extracted information and associated metadata. |
| [Original Extraction Results](Evidence/data_scientist_results_original.json) | Original extraction conducted on 16 December 2026. |
| [Verification Extraction Results](Evidence/data_scientist_results_verification.json) | Subsequent extraction conducted on 17 December 2026 to verify reproducibility. |
| [Python Implementation Evidence](Evidence/python_source_code.pdf) | Visual documentation of the Python source code. |
| [Execution Evidence](Evidence/python_execution_results.png) | Terminal evidence demonstrating successful application execution. |
| [JSON Output Evidence](Evidence/json_output_evidence.pdf) | Visual documentation of the extracted information and associated metadata. |
| [Module Wiki Contribution](Evidence/module_wiki_contribution.pdf) | Evidence of the academic contribution published on the University of Essex Online Module Wiki. |
| [Complete Evidence Register](Evidence/README.md) | Comprehensive register of supporting technical and academic evidence. |

The original and verification results have been retained separately to support reproducibility, transparency, data traceability and academic integrity.


## Critical Evaluation

Although the successful execution of the application demonstrated the technical feasibility of automated data collection, successful extraction does not necessarily establish the accuracy, completeness or representativeness of the collected information.

Keyword-based filtering may exclude relevant information expressed through alternative terminology. Furthermore, changes to website structures may affect the reliability and maintainability of the extraction process.

The credibility of the original information source must also be considered, particularly when extracted information is intended to support analytical or organisational decision-making.

Consequently, automated data collection should incorporate appropriate validation, exception handling, source evaluation and monitoring mechanisms.

## Ethical and Legal Considerations

Responsible web scraping requires consideration of:

- Website terms of use.
- Copyright and intellectual property rights.
- Privacy and personal information protection.
- Website access restrictions.
- Responsible HTTP request frequency.
- Appropriate attribution of information sources.
- Data quality and information integrity.

Public accessibility does not necessarily imply unrestricted permission to collect, reproduce or redistribute information.

## Application to Professional Practice

Within the engineering consulting environment, automated web data collection can support:

- Tender opportunity identification.
- Market intelligence.
- Regulatory monitoring.
- Industry research.
- Competitive intelligence.
- Automated data acquisition pipelines.
- Enterprise analytical solutions.

However, professional implementations require appropriate governance, validation and monitoring mechanisms to ensure that collected information remains reliable, legally appropriate and suitable for its intended purpose.


## Module Wiki Contribution and Collaborative Engagement

The findings of the practical activity were published in the University of Essex Online Module Wiki under the title:

**Web Scraping and Structured Data Extraction Using Python**

The contribution documented the methodology, practical findings, critical evaluation and ethical considerations associated with automated web-based data collection.

Publishing the findings provided an opportunity to contribute to the collective learning environment and share practical knowledge with fellow students.

However, at the time of reviewing the Module Wiki on 17 December 2026, no other student contributions relating to this practical activity were identified. Consequently, there was no opportunity to provide peer feedback.

This limitation is acknowledged to ensure that the portfolio accurately reflects the collaborative activities undertaken.

## Skills Developed

- Python programming.
- HTTP requests and web-based data retrieval.
- HTML parsing using Beautiful Soup.
- Automated information extraction.
- Keyword-based data filtering.
- JSON data generation and storage.
- Critical evaluation of automated data collection.
- Ethical and responsible information management.
- Technical documentation and version control.

## References

- Python Software Foundation. Python Documentation. Available at: https://docs.python.org/3/
- Requests. Requests Documentation. Available at: https://requests.readthedocs.io/
- Beautiful Soup. Beautiful Soup Documentation. Available at: https://www.crummy.com/software/BeautifulSoup/bs4/doc/  
- Wikipedia contributors (2026) *Data science*. Available at: https://en.wikipedia.org/wiki/Data_scientist (Accessed: 16 December 2026).


### Data Source Attribution

The textual passages contained in the generated JSON file originate from Wikipedia contributors and have been extracted for educational and academic purposes.

Source: https://en.wikipedia.org/wiki/Data_scientist

Article history and contributor attribution: https://en.wikipedia.org/w/index.php?title=Data_science&action=history

Wikipedia text is generally available under the Creative Commons Attribution-ShareAlike 4.0 International Licence, subject to applicable exceptions.

Licence: https://creativecommons.org/licenses/by-sa/4.0/

The extracted content has been reformatted into JSON and is not presented as original authored material.


## Navigation

- [Return to Unit 3](../README.md)
- [Return to Deciphering Big Data Module](../../README.md)
