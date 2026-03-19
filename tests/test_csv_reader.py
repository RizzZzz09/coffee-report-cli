from pathlib import Path

import pytest

from app.exceptions import FileAccessError
from app.readers.csv_reader import CSVReader


def create_csv_file(tmp_path: Path, name: str, content: str) -> Path:
    file_path = tmp_path / name
    file_path.write_text(content, encoding="utf-8")
    return file_path


def test_read_files_from_single_file(tmp_path: Path) -> None:
    csv_content = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика\n"
        "Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика\n"
    )

    csv_file = create_csv_file(tmp_path, "test_csv_file.csv", csv_content)

    reader = CSVReader()
    records = reader.read_files([csv_file])

    assert len(records) == 2

    first_record = records[0]

    assert first_record.student == "Алексей Смирнов"
    assert first_record.exam == "Математика"
    assert first_record.coffee_spent == 450


def test_read_files_from_multiple_files(tmp_path: Path) -> None:
    csv_content_first_file = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика\n"
        "Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика\n"
    )

    csv_content_second_file = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Ольга Новикова,2024-06-06,170,7.5,5,отл,Физика\n"
        "Никита Соловьев,2024-06-08,610,2.5,18,труп,Физика\n"
    )

    csv_content_third_file = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Татьяна Васильева,2024-06-12,300,5.5,10,устал,Программирование\n"
        "Виктория Федорова,2024-06-12,160,8.5,2,отл,Программирование\n"
    )

    first_csv_file = create_csv_file(
        tmp_path, "test_first_csv_file.csv", csv_content_first_file
    )
    second_csv_file = create_csv_file(
        tmp_path, "test_second_csv_file.csv", csv_content_second_file
    )
    third_csv_file = create_csv_file(
        tmp_path, "test_third_csv_file.csv", csv_content_third_file
    )

    reader = CSVReader()
    records = reader.read_files([first_csv_file, second_csv_file, third_csv_file])

    assert len(records) == 6

    all_students = [record.student for record in records]

    assert "Алексей Смирнов" in all_students
    assert "Ольга Новикова" in all_students
    assert "Татьяна Васильева" in all_students


def test_type_conversion(tmp_path: Path) -> None:
    csv_content = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика\n"
        "Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика\n"
    )

    csv_file = create_csv_file(tmp_path, "test_csv_file.csv", csv_content)

    reader = CSVReader()
    records = reader.read_files([csv_file])

    first_record = records[0]

    assert isinstance(first_record.student, str)
    assert isinstance(first_record.date, str)
    assert isinstance(first_record.coffee_spent, float)
    assert isinstance(first_record.sleep_hours, float)
    assert isinstance(first_record.study_hours, int)
    assert isinstance(first_record.mood, str)
    assert isinstance(first_record.exam, str)


def test_file_access_error(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.csv"

    reader = CSVReader()

    with pytest.raises(FileAccessError):
        reader.read_files([missing_file])
