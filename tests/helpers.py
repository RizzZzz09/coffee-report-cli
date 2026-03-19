from pathlib import Path

from app.models.records import StudentExamRecord


def create_csv_file(tmp_path: Path, name: str, content: str) -> Path:
    file_path = tmp_path / name
    file_path.write_text(content, encoding="utf-8")
    return file_path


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
