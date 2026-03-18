from abc import ABC, abstractmethod

from app.models.records import StudentExamRecord
from app.models.report_row import ReportRow


class BaseReport(ABC):
    name: str
    headers: list[str]

    @abstractmethod
    def build(self, records: list[StudentExamRecord]) -> list[ReportRow]: ...
