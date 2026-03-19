import argparse
import sys
from pathlib import Path

from app.exceptions import AppError
from app.renderers.table_renderer import TableRenderer
from app.services.report_service import ReportService


def main() -> None:
    parser = argparse.ArgumentParser(description="Скрипт для генерации отчетов")

    parser.add_argument(
        "--files",
        nargs="+",
        type=Path,
        help="Список путей к файлам",
        required=True,
    )
    parser.add_argument(
        "--report",
        type=str,
        help="Название отчета",
        required=True,
    )

    args = parser.parse_args()

    service = ReportService()
    renderer = TableRenderer()

    try:
        headers, rows = service.build_report(files=args.files, report_name=args.report)
        table = renderer.render(headers=headers, rows=rows)
    except AppError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    else:
        print(table)


if __name__ == "__main__":
    main()
