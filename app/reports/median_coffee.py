import statistics

from app.models.records import StudentExamRecord
from app.models.report_row import ReportRow
from app.reports.base import BaseReport


class MedianCoffeeReport(BaseReport):
    name = "median-coffee"
    headers = ["student", "median_coffee"]

    def build(self, records: list[StudentExamRecord]) -> list[ReportRow]:
        student_expenses: dict[str, list[float]] = {}
        report_rows = []

        for record in records:
            student_expenses.setdefault(record.student, []).append(record.coffee_spent)

        for student_name, expenses in student_expenses.items():
            median_value = statistics.median(expenses)
            report_row = ReportRow(student=student_name, median_coffee=median_value)
            report_rows.append(report_row)

        return sorted(report_rows, key=lambda x: x.median_coffee, reverse=True)
