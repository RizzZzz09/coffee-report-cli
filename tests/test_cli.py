from pathlib import Path
from unittest.mock import Mock

import pytest

from app.exceptions import FileAccessError, UnsupportedReportError
from app.main import main


def test_cli_success_output(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    files = ["math.csv", "physics.csv"]

    mocked_service = Mock()
    mocked_service.build_report.return_value = (
        ["student", "median_coffee"],
        [
            Mock(student="Алексей Смирнов", median_coffee=450),
            Mock(student="Дарья Петрова", median_coffee=250),
        ],
    )

    mocked_renderer = Mock()
    mocked_renderer.render.return_value = "TABLE OUTPUT"

    monkeypatch.setattr("app.main.ReportService", lambda: mocked_service)
    monkeypatch.setattr("app.main.TableRenderer", lambda: mocked_renderer)

    monkeypatch.setattr(
        "sys.argv",
        ["prog", "--files", *files, "--report", "median-coffee"],
    )

    main()

    captured = capsys.readouterr()

    assert "TABLE OUTPUT" in captured.out

    mocked_service.build_report.assert_called_once_with(
        files=[Path(f) for f in files],
        report_name="median-coffee",
    )
    mocked_renderer.render.assert_called_once()


def test_cli_unknown_report_error(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    files = ["math.csv"]

    mocked_service = Mock()
    mocked_service.build_report.side_effect = UnsupportedReportError("unknown")

    monkeypatch.setattr("app.main.ReportService", lambda: mocked_service)

    monkeypatch.setattr(
        "sys.argv",
        ["prog", "--files", *files, "--report", "unknown"],
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 1

    captured = capsys.readouterr()

    assert "unknown" in captured.err.lower()

    mocked_service.build_report.assert_called_once_with(
        files=[Path("math.csv")],
        report_name="unknown",
    )


def test_cli_file_access_error(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    files = ["missing.csv"]

    mocked_service = Mock()
    mocked_service.build_report.side_effect = FileAccessError("missing.csv")

    monkeypatch.setattr("app.main.ReportService", lambda: mocked_service)

    monkeypatch.setattr(
        "sys.argv",
        ["prog", "--files", *files, "--report", "median-coffee"],
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 1

    captured = capsys.readouterr()
    assert "missing.csv" in captured.err.lower()

    mocked_service.build_report.assert_called_once_with(
        files=[Path("missing.csv")],
        report_name="median-coffee",
    )
