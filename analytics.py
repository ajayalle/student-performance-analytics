"""Dataset schema, validation and student performance calculations."""

import numpy as np
import pandas as pd


# These are the subject columns found in the supplied studentdata.csv file.
SUBJECT_COLUMNS = [
    "python_marks",
    "maths_marks",
    "data_analysis_marks",
    "communication_marks",
    "programming_marks",
]

SUBJECT_LABELS = {
    "python_marks": "Python",
    "maths_marks": "Mathematics",
    "data_analysis_marks": "Data Analysis",
    "communication_marks": "Communication",
    "programming_marks": "Programming",
}

REQUIRED_COLUMNS = [
    "STUDENT_ID",
    "NAME",
    "DEPARTMENT",
    *SUBJECT_COLUMNS,
    "attendance_percent",
]


def load_dataset(file_path):
    """Read and validate the student CSV file."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Keep studentdata.csv in the same folder as main.py, "
            "or run: python main.py --data path/to/studentdata.csv"
        )

    data = pd.read_csv(file_path, dtype={column: "string" for column in ["STUDENT_ID", "NAME", "DEPARTMENT"]})

    # Remove empty columns that may be added by spreadsheet exports.
    data = data.dropna(axis=1, how="all")

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing_columns:
        raise ValueError(
            "The dataset is missing these required columns: "
            + ", ".join(missing_columns)
        )

    data = data[REQUIRED_COLUMNS].copy()

    if data.empty:
        raise ValueError("The dataset has no student records.")

    for column in ["STUDENT_ID", "NAME", "DEPARTMENT"]:
        data[column] = data[column].str.strip()
        if data[column].isna().any() or data[column].eq("").any():
            raise ValueError(f"Column '{column}' cannot contain empty or whitespace-only values.")

    if data["STUDENT_ID"].duplicated().any():
        duplicate_ids = data.loc[
            data["STUDENT_ID"].duplicated(), "STUDENT_ID"
        ].astype(str).tolist()
        raise ValueError("Duplicate student IDs found: " + ", ".join(duplicate_ids))

    numeric_columns = SUBJECT_COLUMNS + ["attendance_percent"]
    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

        if data[column].isna().any():
            raise ValueError(
                f"Column '{column}' contains missing or non-numeric values."
            )

        if not data[column].between(0, 100).all():
            raise ValueError(
                f"Values in '{column}' must be between 0 and 100."
            )

    return data


def assign_grade(average):
    """Assign a grade based on the student's average marks."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= 35:
        return "E"
    return "F"


def process_student_data(data):
    """Calculate student totals, averages, grades, and status."""
    results = data.copy()

    results["total_marks"] = results[SUBJECT_COLUMNS].sum(axis=1)
    results["average_marks"] = results[SUBJECT_COLUMNS].mean(axis=1).round(2)
    results["grade"] = results["average_marks"].apply(assign_grade)

    # A student passes only when every subject mark is at least 35.
    passed_all_subjects = results[SUBJECT_COLUMNS].ge(35).all(axis=1)
    results["result"] = np.where(passed_all_subjects, "PASS", "FAIL")

    # Attendance labels use a project-defined 75% threshold.
    results["attendance_status"] = np.where(
        results["attendance_percent"] >= 75,
        "Satisfactory",
        "Low",
    )

    return results


