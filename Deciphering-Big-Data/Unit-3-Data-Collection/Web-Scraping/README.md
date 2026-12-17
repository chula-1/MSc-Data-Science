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

## Portfolio Evidence

| Evidence | Description |
|---|---|
| [Python Source Code](web_scraping.py) | Application developed for automated information extraction |
| [JSON Results](scraped_data.json) | Extracted information and associated metadata |
| [Module Wiki Contribution](Module-Wiki-Contribution.md) | Academic contribution documenting the practical activity |
| [Execution Evidence](Evidence/) | Screenshots demonstrating practical implementation and results |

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
- Wikipedia. Available at: https://www.wikipedia.org/

## Navigation

- [Return to Unit 3](../README.md)
- [Return to Deciphering Big Data Module](../../README.md)
