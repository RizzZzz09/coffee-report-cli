from dataclasses import astuple

from tabulate import tabulate

from app.models.report_row import ReportRow


class TableRenderer:
    def render(self, rows: list[ReportRow], headers: list[str]) -> str:
        res_list = [list(astuple(row)) for row in rows]
        table = tabulate(res_list, headers=headers, tablefmt="grid")
        return table
