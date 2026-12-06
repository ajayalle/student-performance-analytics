"""Console reports and spreadsheet-safe file exports."""

from analytics import SUBJECT_COLUMNS, SUBJECT_LABELS


def print_heading(title):
    """Print a clear section heading."""
    print("\n" + "=" * 82)
    print(f"  {title}")
    print("=" * 82)


def show_class_summary(results):
    """Display overall class performance."""
    student_count = len(results)
    pass_count = int((results["result"] == "PASS").sum())
    fail_count = student_count - pass_count
    pass_percentage = (pass_count / student_count) * 100
    class_average = results["average_marks"].mean()

    top_student = results.loc[results["average_marks"].idxmax()]
    lowest_student = results.loc[results["average_marks"].idxmin()]

    print_heading("STUDENT PERFORMANCE ANALYTICS | CLASS OVERVIEW")
    print(f"Total students             : {student_count}")
    print(f"Class average               : {class_average:.2f} / 100")
    print(f"Students passed             : {pass_count}")
    print(f"Students failed             : {fail_count}")
    print(f"Pass percentage             : {pass_percentage:.2f}%")
    print(
        f"Highest average             : {top_student['average_marks']:.2f} "
        f"({top_student['NAME']})"
    )
    print(
        f"Lowest average              : {lowest_student['average_marks']:.2f} "
        f"({lowest_student['NAME']})"
    )


def show_top_performers(results):
    """Display the five students with the highest averages."""
    print_heading("TOP 5 PERFORMING STUDENTS")
    columns = ["STUDENT_ID", "NAME", "DEPARTMENT", "average_marks", "grade"]
    top_five = results.nlargest(5, "average_marks")[columns]
    print(top_five.to_string(index=False))


def show_subject_analysis(results):
    """Display subject averages and identify the strongest subject."""
    subject_averages = results[SUBJECT_COLUMNS].mean().sort_values(ascending=False)

    print_heading("SUBJECT-WISE PERFORMANCE")
    for subject, average in subject_averages.items():
        label = SUBJECT_LABELS[subject]
        bar = "█" * int(round(average / 5))
        print(f"{label:<20} {average:>6.2f}/100  {bar}")

    best_subject = subject_averages.index[0]
    print(
        f"\nBest-performing subject: {SUBJECT_LABELS[best_subject]} "
        f"({subject_averages[best_subject]:.2f}/100)"
    )


def show_department_analysis(results):
    """Compare average performance across departments."""
    department_summary = (
        results.groupby("DEPARTMENT", as_index=False)
        .agg(
            student_count=("STUDENT_ID", "count"),
            average_marks=("average_marks", "mean"),
        )
        .sort_values("average_marks", ascending=False)
    )
    department_summary["average_marks"] = department_summary["average_marks"].round(2)

    print_heading("DEPARTMENT-WISE PERFORMANCE")
    print(department_summary.to_string(index=False))
    return department_summary


def show_attendance_analysis(results):
    """Summarize student attendance."""
    low_attendance = results[results["attendance_percent"] < 75]
    average_attendance = results["attendance_percent"].mean()

    print_heading("ATTENDANCE INSIGHTS")
    print(f"Average attendance                 : {average_attendance:.2f}%")
    print(f"Students below 75% attendance      : {len(low_attendance)}")

    if not low_attendance.empty:
        print("\nStudents needing attendance attention:")
        print(
            low_attendance[["STUDENT_ID", "NAME", "attendance_percent"]]
            .sort_values("attendance_percent")
            .to_string(index=False)
        )


def show_all_results(results):
    """Display the complete student-wise result table."""
    print_heading("COMPLETE STUDENT RESULTS")
    columns = [
        "STUDENT_ID",
        "NAME",
        "DEPARTMENT",
        "total_marks",
        "average_marks",
        "grade",
        "result",
        "attendance_percent",
        "attendance_status",
    ]
    print(
        results[columns]
        .sort_values("average_marks", ascending=False)
        .to_string(index=False)
    )


def spreadsheet_safe_text(value):
    """Neutralize spreadsheet formulas in untrusted text fields."""
    if isinstance(value, str) and (value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n"))):
        return "\'" + value
    return value


def spreadsheet_safe_frame(frame, columns):
    """Return an export copy without changing the analytical results."""
    safe = frame.copy()
    for column in columns:
        if column in safe.columns:
            safe[column] = safe[column].map(spreadsheet_safe_text)
    return safe


def save_reports(results, department_summary, output_dir):
    """Save calculated results and summaries to CSV/text files."""
    output_dir.mkdir(parents=True, exist_ok=True)

    spreadsheet_safe_frame(results, ["STUDENT_ID", "NAME", "DEPARTMENT"]).to_csv(
        output_dir / "student_results.csv", index=False
    )
    spreadsheet_safe_frame(department_summary, ["DEPARTMENT"]).to_csv(
        output_dir / "department_analysis.csv", index=False
    )

    subject_averages = results[SUBJECT_COLUMNS].mean().sort_values(ascending=False)
    pass_count = int((results["result"] == "PASS").sum())
    fail_count = len(results) - pass_count
    top_student = results.loc[results["average_marks"].idxmax()]
    lowest_student = results.loc[results["average_marks"].idxmin()]

    report_lines = [
        "STUDENT PERFORMANCE ANALYTICS - SUMMARY REPORT",
        "=" * 48,
        f"Total students: {len(results)}",
        f"Class average: {results['average_marks'].mean():.2f}/100",
        f"Passed: {pass_count}",
        f"Failed: {fail_count}",
        f"Pass percentage: {pass_count / len(results) * 100:.2f}%",
        f"Highest average: {top_student['average_marks']:.2f} ({top_student['NAME']})",
        f"Lowest average: {lowest_student['average_marks']:.2f} ({lowest_student['NAME']})",
        "",
        "Subject averages:",
    ]

    for subject, average in subject_averages.items():
        report_lines.append(f"- {SUBJECT_LABELS[subject]}: {average:.2f}/100")

    with open(output_dir / "summary_report.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(report_lines) + "\n")


