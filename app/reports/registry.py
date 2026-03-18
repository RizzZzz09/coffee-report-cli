from app.exceptions import UnsupportedReportError
from app.reports.base import BaseReport
from app.reports.median_coffee import MedianCoffeeReport


class ReportRegistry:
    _report_map = {
        "median-coffee": MedianCoffeeReport,
    }

    def get_report(self, name: str) -> BaseReport:
        try:
            report = self._report_map[name]
        except KeyError as error:
            raise UnsupportedReportError(report_name=name) from error
        else:
            return report()
