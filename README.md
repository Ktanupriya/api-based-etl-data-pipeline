# API-Based ETL Data Pipeline

## Project Overview

This project demonstrates an automated ETL (Extract, Transform, Load)
pipeline using Python.

It extracts user data from a REST API, transforms and cleans the
JSON data, and loads the processed records into an SQLite database.

## ETL Workflow
1. Extract user data from a REST API.
2. Store the raw data in JSON format.
3. Transform and clean the extracted data.
4. Save the cleaned data as JSON.
5. Load the transformed records into SQLite.
6. Maintain pipeline logs and handle errors.

## Key Features
- Automated ETL workflow (Extract, Transform, Load)
- REST API data extraction
- JSON data cleaning and transformation
- SQLite database integration
- Modular Python functions
- Exception handling and logging

## Technologies Used

- Python
- REST API
- JSON
- SQLite
- SQL
- Logging
- Exception Handling

## Project Structure

```text
Lesson_08_API_ETL_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│
├── extract.py
├── transform.py
├── load.py
├── pipeline.py
├── .gitignore
└── README.md
