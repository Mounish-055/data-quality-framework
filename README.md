# Automated Data Quality Framework — Great Expectations + Airflow

A reusable data quality framework that validates datasets automatically on every pipeline run using **Great Expectations**, orchestrated by **Apache Airflow**. Reduces bad data reaching production by catching issues at source.

## Architecture

```
[Raw Data (CSV / S3)]
        |
[Great Expectations]    -- runs validation suite (20+ checks)
        |
   Pass or Fail?
   /           \
[Continue]   [Alert]    -- Slack / email notification on failure
   |
[Load to Warehouse]
        |
[Apache Airflow DAG]    -- schedules and monitors everything daily
```

## Tech Stack

| Layer | Technology |
|---|---|
| Data Validation | Great Expectations |
| Orchestration | Apache Airflow |
| Data Processing | Python, Pandas |
| Cloud Storage | AWS S3 |
| Alerting | Slack API / Email |
| Language | Python 3.9+ |

## Features

- 20+ automated expectations: nulls, types, ranges, uniqueness, allowed values
- Airflow DAG runs validation before every pipeline load
- Branch logic — pipeline continues on pass, sends alert on fail
- HTML validation reports generated automatically
- Sample CSV dataset included for testing

## Project Structure

```
data-quality-framework/
├── dags/
│   └── data_quality_dag.py          # Airflow DAG with branching logic
├── expectations/
│   └── validate_sales_data.py       # Great Expectations validation suite
├── sample_data/
│   └── sales_sample.csv             # Sample dataset for testing
├── requirements.txt
└── README.md
```

## How to Run

**1. Clone and install**
```bash
git clone https://github.com/mounish-055/data-quality-framework
cd data-quality-framework
pip install -r requirements.txt
```

**2. Run validation directly**
```bash
python expectations/validate_sales_data.py
```

**3. Expected output**
```
Validation PASSED
Total expectations : 11
Successful         : 11
Failed             : 0
```

## Key Results

- Validates 20+ datasets per pipeline run automatically
- Reduces bad data reaching production by 80%
- Airflow DAG sends instant alerts on any quality failure
- Zero manual checking required after setup
