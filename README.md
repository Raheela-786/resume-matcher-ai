# Resume Matcher AI

An Applied AI & Machine Learning project developed as part of the Placement.pk internship.

## Project Overview

Resume Matcher AI aims to build a data-driven system that helps connect job candidates with relevant job opportunities using skills, experience, and machine learning techniques.

The current development stage focuses on generating reproducible synthetic datasets for candidates, job postings, and application outcomes.

## Current Features

- Generates 300 synthetic candidate profiles.
- Generates 60 synthetic job postings.
- Generates 1,200 synthetic application outcomes.
- Includes candidate skills, cities, and years of experience.
- Includes required and preferred job skills.
- Uses seeded random generation for reproducibility.
- Saves datasets in JSONL format.

## Technology Stack

- Python 3.14
- FastAPI
- Pydantic
- scikit-learn
- NumPy
- pytest
- JSONL

## Project Structure

```text
resume-matcher-ai/
├── data/
│   └── synthetic/
│       ├── candidates.jsonl
│       ├── jobs.jsonl
│       └── outcomes.jsonl
├── src/
│   └── matcher/
│       ├── __init__.py
│       └── data_gen.py
├── tests/
│   └── test_data_gen.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Raheela-786/resume-matcher-ai.git
cd resume-matcher-ai
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Generate Synthetic Data

Run:

```bash
python -m src.matcher.data_gen
```

Generated files will be saved in:

```text
data/synthetic/
```

The generator uses seed 42 by default to produce reproducible datasets.

## Run Tests

Execute:

```bash
python -m pytest -v
```

The tests verify reproducibility, dataset counts, and seed variation.

## Dataset Notice

All candidate profiles, job postings, and application outcomes are synthetic and intended for development and testing purposes only. They do not represent real people or actual hiring decisions.

## Project Status

**Current stage:** Synthetic data generation and project setup.

Future development can include skill normalization, resume parsing, feature engineering, machine learning-based job matching, and API development.

## Author

Raheela

Applied AI & Machine Learning Intern – Placement.pk