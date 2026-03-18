from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class StudentExamRecord:
    student: str
    date: str
    coffee_spent: float
    sleep_hours: float
    study_hours: int
    mood: str
    exam: str
