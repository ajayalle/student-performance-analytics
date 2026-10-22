# Student Performance Analytics System

> A Python data-analysis project for the EWB Courses “Python with AI” assignment.

A clean, beginner-friendly analytics tool that reads student records from a CSV file and produces marks summaries, grades, pass/fail results, subject averages, department comparisons, attendance insights, and a ranked top-five list.

**Important:** This project uses rule-based data analysis. It does not claim to train or use a machine-learning model, because the assignment specifically says advanced machine learning is not required.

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
├── main.py
├── functions.py
├── students.csv
├── requirements.txt
├── README.md
├── Project_Documentation.pdf
└── outputs/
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

To use another dataset:

```bash
python main.py --data path/to/your_students.csv
```

## Dataset format

The included `students.csv` has 25 sample student records. Marks and attendance are on a 0–100 scale. Replace the sample records with permitted data if your trainer provides an official dataset. Do not upload private student data without permission.

Columns: `student_id`, `name`, `department`, `python_marks`, `maths_marks`, `data_analysis_marks`, `communication_marks`, `programming_marks`, `attendance_percent`.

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

## Learning outcomes

This project demonstrates CSV handling, DataFrames, numerical calculations, functions, loops/iteration through analysis output, conditions, validation, grouping, sorting, and report generation.

## Before submission

- [ ] Run `python main.py` successfully.
- [ ] Check generated files in `outputs/`.
- [ ] Read and understand `main.py` and `functions.py`.
- [ ] Add screenshots of your own run to your documentation if requested.
- [ ] Create your GitHub repository and confirm the files are visible.
- [ ] Submit the repository URL using the Google Form supplied by EWB Courses.

**Academic integrity note:** Use this as a starter project, run it yourself, and be prepared to explain the calculations and rules. Follow your trainer's instructions on permitted assistance and dataset use.
