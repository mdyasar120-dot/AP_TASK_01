# Task 1: Data Immersion & Wrangling

## Overview

This repository contains the work completed for **Task 1 - Data Immersion & Wrangling** as part of the **Data Analytics Internship at ApexPlanet**.

The objective of this task was to understand, assess, clean, and prepare a dataset for analysis by applying fundamental data preprocessing techniques.

---

## Dataset

**Dataset:** Superstore Sales Dataset

The dataset contains sales transactions, customer information, shipping details, and product-related data that can be used for business analytics and decision-making.

---

## Objectives

* Understand the dataset structure and variables
* Create a data dictionary
* Assess data quality
* Handle missing values and inconsistencies
* Detect and analyze outliers
* Perform data transformations
* Generate an analysis-ready dataset

---

## Data Quality Assessment

### Issues Identified

* Missing Postal Code values
* Order Date and Ship Date stored as strings
* Country column contained only one unique value across all records
* Sales outliers detected using the IQR method

### Data Profiling Performed

* Missing value analysis
* Duplicate record check
* Data type validation
* Outlier detection
* Feature relevance assessment

---

## Data Cleaning & Transformation

### Cleaning Steps

1. Handled missing Postal Code values.
2. Converted date columns to datetime format.
3. Removed redundant columns where necessary.
4. Checked and removed duplicate records.
5. Standardized dataset structure.

### Feature Engineering

Created new columns:

#### Delivery Days

Calculated the number of days between Order Date and Ship Date.

#### Sales Outlier Flag

Created a flag column to identify outliers using the IQR method.

#### Additional Time Features

Extracted useful date-related information for future analysis.

---

## Tools & Technologies

* Python
* Pandas
* NumPy
* VS Code
* GitHub

---

## Project Structure

```text
Task-1-Data-Wrangling/
│
├── dataset/
│   └── Superstore.csv
│
├── output/
│   └── cleaned_superstore.csv
│
├── task1.py
│
├── Data_Dictionary.csv
│
├── Data_Quality_Report.txt
│
└── README.md
```

---

## Deliverables

* Data Dictionary
* Data Cleaning Script
* Data Quality Report
* Cleaned Dataset
* GitHub Repository

---

## Learning Outcomes

Through this task, I gained hands-on experience in:

* Data exploration
* Data quality assessment
* Data cleaning techniques
* Feature engineering
* Preparing datasets for analysis
* Using Python and Pandas for real-world data preprocessing

---

## Author

**Mohammed Yasar**

Data Analytics Intern – ApexPlanet
