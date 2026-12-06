# Reproducible project demonstration

Use the deliberately fictional three-record dataset in [sample_students.csv](sample_students.csv). It contains no real student identifiers or grades.

From the repository root, install the application dependencies and run:

```bash
python -m pip install -r requirements.txt
python main.py --data docs/sample_students.csv --output outputs/demo
```

## Expected results

| Metric | Expected value |
| --- | ---: |
| Records | 3 |
| Class average | 69.00% |
| Students passing every subject | 2 |
| Students failing at least one subject | 1 |
| Pass percentage | 66.67% |
| Attendance below 75% | 1 |

These are the expected results from the supplied synthetic fixture and documented rules. The regression test `test_documented_synthetic_demo` checks these results by executing the CLI. Check the generated `student_results.csv`, `department_analysis.csv` and `summary_report.txt` under `outputs/demo/`. The third record illustrates that a student can have an average above 35 while failing one subject.

Run `python -m unittest discover -s tests -v` for automated regression checks.
