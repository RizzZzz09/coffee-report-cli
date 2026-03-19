from app.models.records import StudentExamRecord
from app.reports.median_coffee import MedianCoffeeReport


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


def test_build_report_with_correct_median() -> None:
    records = [
        create_record("Алексей Смирнов", 450),
        create_record("Алексей Смирнов", 500, date="2024-06-02"),
        create_record("Алексей Смирнов", 550, date="2024-06-03"),
    ]

    report = MedianCoffeeReport()
    rows = report.build(records)

    assert len(rows) == 1

    first_row = rows[0]

    assert first_row.student == "Алексей Смирнов"
    assert first_row.median_coffee == 500


def test_build_report_merges_records_for_same_student() -> None:
    records = [
        create_record("Дарья Петрова", 200, exam="Математика"),
        create_record("Дарья Петрова", 350, date="2024-06-02", exam="Физика"),
        create_record("Дарья Петрова", 250, date="2024-06-03", exam="Программирование"),
    ]

    report = MedianCoffeeReport()
    rows = report.build(records)

    assert len(rows) == 1

    first_row = rows[0]

    assert first_row.student == "Дарья Петрова"
    assert first_row.median_coffee == 250


def test_build_report_sorts_rows_in_descending_order() -> None:
    records = [
        create_record("Мария Соколова", 100),
        create_record("Мария Соколова", 150, date="2024-06-02"),
        create_record("Иван Кузнецов", 600),
        create_record("Иван Кузнецов", 700, date="2024-06-02"),
        create_record("Дарья Петрова", 250),
        create_record("Дарья Петрова", 300, date="2024-06-02"),
    ]

    report = MedianCoffeeReport()
    rows = report.build(records)

    assert len(rows) == 3

    assert rows[0].student == "Иван Кузнецов"
    assert rows[0].median_coffee == 650

    assert rows[1].student == "Дарья Петрова"
    assert rows[1].median_coffee == 275

    assert rows[2].student == "Мария Соколова"
    assert rows[2].median_coffee == 125


def test_build_report_for_multiple_students() -> None:
    records = [
        create_record("Алексей Смирнов", 450),
        create_record("Алексей Смирнов", 550, date="2024-06-02"),
        create_record("Ольга Новикова", 170),
        create_record("Ольга Новикова", 230, date="2024-06-02"),
        create_record("Татьяна Васильева", 300),
        create_record("Татьяна Васильева", 500, date="2024-06-02"),
    ]

    report = MedianCoffeeReport()
    rows = report.build(records)

    assert len(rows) == 3

    all_students = [row.student for row in rows]

    assert "Алексей Смирнов" in all_students
    assert "Ольга Новикова" in all_students
    assert "Татьяна Васильева" in all_students


def test_build_report_with_single_record() -> None:
    records = [
        create_record("Виктория Федорова", 160),
    ]

    report = MedianCoffeeReport()
    rows = report.build(records)

    assert len(rows) == 1

    first_row = rows[0]

    assert first_row.student == "Виктория Федорова"
    assert first_row.median_coffee == 160
