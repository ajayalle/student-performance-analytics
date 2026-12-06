"""Command-line entry point for the student performance analytics system."""

from pathlib import Path
import argparse
import sys

# Re-export public helpers for existing imports and regression tests.
from analytics import (
    SUBJECT_COLUMNS, SUBJECT_LABELS, REQUIRED_COLUMNS,
    load_dataset, assign_grade, process_student_data,
)
from reports import (
    print_heading, show_class_summary, show_top_performers,
    show_subject_analysis, show_department_analysis, show_attendance_analysis,
    show_all_results, spreadsheet_safe_text, spreadsheet_safe_frame, save_reports,
)

BASE_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(
        description="Analyse student marks and attendance from a CSV dataset."
    )
    parser.add_argument(
        "--data",
        default=str(BASE_DIR / "studentdata.csv"),
        help="Path to the student CSV dataset (default: studentdata.csv)",
    )
    parser.add_argument(
        "--output",
        default=str(BASE_DIR / "outputs"),
        help="Folder for generated reports (default: outputs)",
    )
    args = parser.parse_args()

    try:
        data = load_dataset(Path(args.data))
        results = process_student_data(data)

        show_class_summary(results)
        show_top_performers(results)
        show_subject_analysis(results)
        department_summary = show_department_analysis(results)
        show_attendance_analysis(results)
        show_all_results(results)

        save_reports(results, department_summary, Path(args.output))

        print_heading("PROJECT COMPLETED SUCCESSFULLY")
        print(f"Processed {len(results)} student records.")
        print(f"Reports saved to: {Path(args.output).resolve()}")

    except (OSError, ValueError, KeyError) as error:
        print(f"\nERROR: {error}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
