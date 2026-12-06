"""Run from the repository root: python -m unittest discover -s tests."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from main import (
    REQUIRED_COLUMNS, assign_grade, load_dataset, process_student_data,
    save_reports, spreadsheet_safe_text,
)


class AnalyticsRegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def load(self, rows):
        path = self.root / "test.csv"
        pd.DataFrame(rows, columns=REQUIRED_COLUMNS).to_csv(path, index=False)
        return load_dataset(path)

    def row(self, student_id="001", name="Student A", department="ECE",
            mark=75, attendance=75):
        return [student_id, name, department, *([mark] * 5), attendance]

    def test_preserve_id_and_trim_text(self):
        frame = self.load([self.row(" 001 ", " Student A ", " ECE ")])
        self.assertEqual(frame.loc[0, "STUDENT_ID"], "001")
        self.assertEqual(frame.loc[0, "NAME"], "Student A")
        self.assertEqual(frame.loc[0, "DEPARTMENT"], "ECE")

    def test_blank_identity_fields_rejected(self):
        for index in range(3):
            with self.subTest(index=index):
                row = self.row()
                row[index] = "   "
                with self.assertRaises(ValueError):
                    self.load([row])

    def test_duplicate_ids_after_trimming(self):
        with self.assertRaises(ValueError):
            self.load([self.row("001"), self.row(" 001 ")])

    def test_invalid_marks_rejected(self):
        for mark in [-1, 101, "bad"]:
            with self.subTest(mark=mark), self.assertRaises(ValueError):
                self.load([self.row(mark=mark)])

    def test_grade_and_attendance_boundaries(self):
        frame = self.load([self.row("001", mark=35), self.row("002", mark=34, attendance=74)])
        results = process_student_data(frame)
        self.assertEqual(list(results["result"]), ["PASS", "FAIL"])
        self.assertEqual(list(results["attendance_status"]), ["Satisfactory", "Low"])
        for score, expected in [(90,"A+"),(80,"A"),(70,"B"),(60,"C"),(50,"D"),(35,"E"),(34,"F")]:
            self.assertEqual(assign_grade(score), expected)

    def test_formula_prefixes_and_csv_exports(self):
        for value in ["=1+1", "+1", "-1", "@SUM(1)", "  =1", "\ttext"]:
            self.assertTrue(spreadsheet_safe_text(value).startswith("'"))
        self.assertEqual(spreadsheet_safe_text("Student A"), "Student A")
        frame = self.load([self.row("001", "=1+1", "@ECE")])
        results = process_student_data(frame)
        summary = pd.DataFrame({"DEPARTMENT": ["@ECE"], "student_count": [1], "average_marks": [75]})
        out = self.root / "outputs"
        save_reports(results, summary, out)
        exported = pd.read_csv(out / "student_results.csv", dtype=str)
        self.assertEqual(exported.loc[0, "NAME"], "'=1+1")
        self.assertEqual(exported.loc[0, "STUDENT_ID"], "001")
        exported_summary = pd.read_csv(out / "department_analysis.csv")
        self.assertEqual(exported_summary.loc[0, "DEPARTMENT"], "'@ECE")
        self.assertEqual(results.loc[0, "NAME"], "=1+1")

    def test_cli_entry_point_and_outputs(self):
        path = self.root / "test.csv"
        pd.DataFrame([self.row("001"), self.row("002", mark=34)], columns=REQUIRED_COLUMNS).to_csv(path, index=False)
        output = self.root / "cli-outputs"
        script = Path(__file__).resolve().parents[1] / "main.py"
        result = subprocess.run([sys.executable, str(script), "--data", str(path), "--output", str(output)], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PROJECT COMPLETED SUCCESSFULLY", result.stdout)
        for name in ("student_results.csv", "department_analysis.csv", "summary_report.txt"):
            self.assertTrue((output / name).is_file())
        self.assertIn("Pass percentage: 50.00%", (output / "summary_report.txt").read_text(encoding="utf-8"))

    def test_documented_synthetic_demo(self):
        root = Path(__file__).resolve().parents[1]
        path = root / "docs" / "sample_students.csv"
        output = self.root / "demo-outputs"
        result = subprocess.run(
            [sys.executable, str(root / "main.py"), "--data", str(path), "--output", str(output)],
            capture_output=True, text=True, encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = (output / "summary_report.txt").read_text(encoding="utf-8")
        for expected in ("Total students: 3", "Class average: 69.00/100",
                         "Passed: 2", "Failed: 1", "Pass percentage: 66.67%"):
            self.assertIn(expected, report)
        frame = pd.read_csv(output / "student_results.csv")
        self.assertEqual(int((frame["attendance_status"] == "Low").sum()), 1)
        self.assertTrue((output / "department_analysis.csv").is_file())


if __name__ == "__main__":
    unittest.main()
