class AppError(Exception):
    pass


class FileAccessError(AppError):
    def __init__(self, file_path: str):
        super().__init__(f'Unable to access file at path: "{file_path}"')


class UnsupportedReportError(AppError):
    def __init__(self, report_name: str):
        super().__init__(f'There is no report with the name: "{report_name}"')
