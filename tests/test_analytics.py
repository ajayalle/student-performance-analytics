"""Run from the repository root: python -m unittest discover -s tests."""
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


if __name__ == "__main__":
    unittest.main()
