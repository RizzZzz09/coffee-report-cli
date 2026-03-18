from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ReportRow:
    student: str
    median_coffee: float
