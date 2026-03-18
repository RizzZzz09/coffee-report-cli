import csv
from pathlib import Path

from app.exceptions import FileAccessError
from app.models.records import StudentExamRecord


class CSVReader:
    def _read_file(self, file_path: Path) -> list[StudentExamRecord]:
        records = []
        try:
            with open(file_path, encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    record = StudentExamRecord(
                        student=row["student"],
                        date=row["date"],
                        coffee_spent=float(row["coffee_spent"]),
                        sleep_hours=float(row["sleep_hours"]),
                        study_hours=int(row["study_hours"]),
                        mood=row["mood"],
                        exam=row["exam"],
                    )
                    records.append(record)
        except OSError as error:
            raise FileAccessError(file_path=str(file_path)) from error

        return records

    def read_files(self, file_paths: list[Path]) -> list[StudentExamRecord]:
        all_records = []

        for path in file_paths:
            all_records.extend(self._read_file(path))

        return all_records
