from pathlib import Path
from unittest.mock import Mock

import pytest

from app.exceptions import UnsupportedReportError
from app.models.records import StudentExamRecord
from app.models.report_row import ReportRow
from app.services.report_service import ReportService


def create_record(
    student: str,
    coffee_spent: float,
    date: str = "2024-06-01",
    sleep_hours: float = 6.0,
    study_hours: int = 8,
    mood: str = "норм",
    exam: str = "Математика",
) -> StudentExamRecord:
    return StudentExamRecord(
        student=student,
        date=date,
        coffee_spent=coffee_spent,
        sleep_hours=sleep_hours,
        study_hours=study_hours,
        mood=mood,
        exam=exam,
    )


def test_build_report_returns_headers_and_rows() -> None:
    files = [Path("math.csv"), Path("physics.csv")]
    records = [
        create_record("Алексей Смирнов", 450),
        create_record("Дарья Петрова", 250),
    ]
    rows = [
        ReportRow(student="Алексей Смирнов", median_coffee=450),
        ReportRow(student="Дарья Петрова", median_coffee=250),
    ]
    headers = ["student", "median_coffee"]

    service = ReportService()

    mocked_reader = Mock()
    mocked_reader.read_files.return_value = records

    mocked_report = Mock()
    mocked_report.build.return_value = rows
    mocked_report.headers = headers

    mocked_registry = Mock()
    mocked_registry.get_report.return_value = mocked_report

    service._reader = mocked_reader
    service._report_registry = mocked_registry

    result_headers, result_rows = service.build_report(files, "median-coffee")

    assert result_headers == headers
    assert result_rows == rows

    mocked_reader.read_files.assert_called_once_with(files)
    mocked_registry.get_report.assert_called_once_with("median-coffee")
    mocked_report.build.assert_called_once_with(records)


def test_build_report_raises_error_for_unknown_report() -> None:
    files = [Path("math.csv")]
    records = [
        create_record("Алексей Смирнов", 450),
    ]

    service = ReportService()

    mocked_reader = Mock()
    mocked_reader.read_files.return_value = records

    mocked_registry = Mock()
    mocked_registry.get_report.side_effect = UnsupportedReportError("unknown-report")

    service._reader = mocked_reader
    service._report_registry = mocked_registry

    with pytest.raises(UnsupportedReportError):
        service.build_report(files, "unknown-report")

    mocked_reader.read_files.assert_called_once_with(files)
    mocked_registry.get_report.assert_called_once_with("unknown-report")
