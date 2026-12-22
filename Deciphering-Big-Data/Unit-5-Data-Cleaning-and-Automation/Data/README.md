# Dataset Documentation

## Overview

This directory documents the historical Ebola outbreak dataset used for Unit 5 – Data Cleaning and Automation.

The dataset contains epidemiological reporting observations covering the Ebola outbreak between 2014 and 2016.

## Dataset Sources

- GitHub Repository: https://github.com/imdevskp/ebola_outbreak_dataset
- Humanitarian Data Exchange: https://data.humdata.org/dataset/ebola-cases-2014
- World Health Organization: https://apps.who.int/gho/data/node.ebola-sitrep

The GitHub repository identifies HDX and WHO as underlying data sources.

## Dataset Characteristics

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

## Data Dictionary

| Variable | Description |
|---|---|
| Indicator | Epidemiological reporting indicator |
| Country | Country or reporting entity label |
| Date | Reporting date |
| value | Numerical observation |

## Reproducing the Analysis

Obtain the original dataset from the identified source and save it in this directory using the following filename:

`ebola_2014_2016_raw.csv`

The Python cleaning script processes the original dataset and generates the cleaned dataset and associated quality reports.

## Data Governance and Ethical Considerations

The original dataset is not redistributed within this repository pending verification of its licensing and redistribution conditions.

Although no missing values or exact duplicate records were detected, this does not establish that the dataset is entirely accurate or complete.

Potential reporting inconsistencies, including numbered country labels, were retained and documented to avoid introducing unsupported assumptions during automated processing.

This approach supports responsible data management, transparency, reproducibility and analytical integrity.

---

University of Essex Online | MSc Data Science | Deciphering Big Data | Unit 5
