from openpyxl import load_workbook

class ExcelParser:
    def parse_excel(path: str) -> dict:
        workbook = load_workbook(path)

        sheet = workbook.active

        parsed = {
            "employee_id": sheet["B2"].value,
            "employee_name": sheet["B3"].value,
            "email": sheet["B4"].value,
            "resource": sheet["B5"].value,
            "access_type": sheet["B6"].value,
            "environment": sheet["B7"].value,
            "topic": sheet["B8"].value,
            "duration": sheet["B9"].value,
            "business_justification": sheet["B10"].value,
        }

        return parsed