# API-Based ETL Data Pipeline

## Project Overview

An automated ETL (Extract, Transform, Load) pipeline developed using Python. The project extracts user data from a REST API, transforms and cleans JSON records, and loads the processed data into an SQLite database. A separate validation script checks the completeness of user records.

## ETL Workflow

1. Extract user data from a REST API.
2. Store the raw data in JSON format.
3. Transform and clean the extracted data.
4. Save the cleaned data as JSON.
5. Load the transformed records into SQLite.
6. Validate user records using a separate Python script.
7. Maintain execution logs and handle errors.

## Key Features

- Automated ETL workflow (Extract, Transform, Load)
- REST API data extraction using Python Requests
- JSON data cleaning and transformation
- SQLite database integration
- Modular Python functions
- Data validation for required fields
- Exception handling and logging

## Technologies Used

- Python
- REST APIs
- JSON
- SQLite
- SQL
- Requests
- Logging
- Exception Handling

## Project Structure

```text
api-based-etl-data-pipeline/
│
├── data/
│   ├── raw/
│   │   └── users.json
│   │
│   └── processed/
│       └── clean_users.json
│
├── database/
│   └── users.db
│
├── extract.py
├── transform.py
├── load.py
├── pipeline.py
├── validate_data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Ktanupriya/api-based-etl-data-pipeline.git
```

### 2. Navigate to the Project Directory

```bash
cd api-based-etl-data-pipeline
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## How to Run

### Run the ETL Pipeline

```bash
python pipeline.py
```

### Run Data Validation

```bash
python validate_data.py
```

## Expected Output

The ETL pipeline extracts user records from the API, transforms the data, and loads the processed records into the SQLite database.

The validation script checks the required fields in each user record and displays the total number of valid and invalid records.

## Author

**Tanupriya Kamble**

GitHub: [Ktanupriya](https://github.com/Ktanupriya)
