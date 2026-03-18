from pathlib import Path

from app.models.report_row import ReportRow
from app.readers.csv_reader import CSVReader
from app.reports.registry import ReportRegistry


class ReportService:
    def __init__(self) -> None:
        self._reader = CSVReader()
        self._report_registry = ReportRegistry()

    def build_report(
        self, files: list[Path], report_name: str
    ) -> tuple[list[str], list[ReportRow]]:
        records = self._reader.read_files(files)
        required_report = self._report_registry.get_report(report_name)

        rows = required_report.build(records)
        headers = required_report.headers

        return headers, rows
