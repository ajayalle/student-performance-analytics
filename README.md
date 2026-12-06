# Student Performance Analytics System

[![Quality CI](https://github.com/ajayalle/student-performance-analytics/actions/workflows/regression.yml/badge.svg?branch=main)](https://github.com/ajayalle/student-performance-analytics/actions/workflows/regression.yml)

> A Python data-analysis project for the EWB Courses “Python with AI” assignment.

An analytics tool that reads student records from a CSV file and produces marks summaries, grades, pass/fail results, subject averages, department comparisons, attendance insights, and a ranked top-five list.

[Reproducible demo](docs/DEMO.md) · [Quality workflow](https://github.com/ajayalle/student-performance-analytics/actions/workflows/regression.yml) · [Portfolio](https://ajayalle.vercel.app)

## Features

- Loads and validates student records with **Pandas**
- Uses **NumPy** for attendance status calculations
- Calculates each student's total and average marks
- Assigns grades using a clearly documented grading scale
- Identifies PASS/FAIL using a per-subject passing rule
- Reports class statistics and top performers
- Compares subject and department averages
- Highlights attendance below 75%
- Exports processed results into the `outputs/` directory

## Project structure

```text
student-performance-analytics/
├── main.py          # CLI entry point
├── analytics.py     # Data validation and calculations
├── reports.py       # Console and file reports
├── tests/           # Regression and CLI tests
├── studentdata.csv
├── requirements.txt
├── .gitignore
├── README.md
├── Project_Documentation.pdf
└── outputs/  # generated locally
    ├── student_results.csv
    ├── department_analysis.csv
    └── summary_report.txt
```

## Requirements

- Python 3.9 or newer
- NumPy
- Pandas

## Run locally

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment.
4. Install packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Run:

   ```bash
   python main.py
   ```

To use another dataset (with the same case-sensitive column names):

```bash
python main.py --data path/to/your_students.csv
```

## Tests

Run `python -m unittest discover -s tests` after installing requirements. The suite covers data validation, grading, CSV export safety and CLI report generation.

## Project demonstration

Try the [synthetic sample dataset](docs/sample_students.csv) using the [step-by-step demonstration](docs/DEMO.md). This avoids using the original dataset for public demonstrations.

## Dataset format

The included `studentdata.csv` has 25 sample student records. Marks and attendance are on a 0–100 scale. Replace the sample records with permitted data if your trainer provides an official dataset. Do not upload private student data without permission.

Columns: `STUDENT_ID`, `NAME`, `DEPARTMENT`, `python_marks`, `maths_marks`, `data_analysis_marks`, `communication_marks`, `programming_marks`, `attendance_percent`.

## Rules used

### Grades (average across five subjects)

| Average | Grade |
|---:|:---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 35–49.99 | E |
| Below 35 | F |

### Pass / fail

A student passes only when they score **at least 35 in every subject**. Otherwise, the result is FAIL. This is a project rule, not a claim about any institution's official policy.

### Attendance

Attendance of 75% or above is labelled “Satisfactory”; below 75% is labelled “Low”. This is an analytical threshold for the project.

## Outputs

After running the program, check `outputs/` for:
- `student_results.csv` — all records with calculated fields
- `department_analysis.csv` — department averages
- `summary_report.txt` — class summary and subject averages

## Workflow

CSV input → validation → marks and attendance calculations → grouped analysis → terminal reports and CSV/text exports.

## Limitations

This is descriptive analytics, not a predictive machine-learning model. The sample data is intended for learning; do not publish personal student records or generated reports containing private information.

## Learning outcomes

This project demonstrates CSV handling, DataFrames, numerical calculations, functions, loops/iteration through analysis output, conditions, validation, grouping, sorting, and report generation.

## Continuous integration

CI runs Ruff correctness checks, Python compilation, regression tests, `pip check`, and pip-audit against the installed application package versions. The application dependency list is unchanged. CI tools are installed separately. The audit reports known package advisories, not all possible vulnerabilities.

The badge reports the actual workflow status for `main`.

## Data privacy and licensing

The provenance and publication permissions of the original CSV and PDF have not been established. Prefer the explicitly fictional demo dataset for public examples. Do not publish generated reports containing real student information. No explicit open-source license is currently included; confirm ownership and assignment terms before granting reuse rights.
