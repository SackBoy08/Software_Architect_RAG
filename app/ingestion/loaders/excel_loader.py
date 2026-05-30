from pathlib import Path

from openpyxl import load_workbook

from app.ingestion.loaders.base_loader import BaseLoader


class ExcelLoader(BaseLoader):

    def load(self, file_path: str):

        path = Path(file_path)

        workbook = load_workbook(
            filename=path,
            data_only=True
        )

        documents = []

        for sheet in workbook.worksheets:

            headers = []

            for index, row in enumerate(sheet.iter_rows(values_only=True)):

                if index == 0:

                    headers = [
                        str(cell).strip()
                        if cell else f"column_{i}"

                        for i, cell in enumerate(row)
                    ]

                    continue

                row_data = {}

                for header, value in zip(headers, row):

                    row_data[header] = str(value).strip() if value else ""

                content = "\n".join([
                    f"{key}: {value}"
                    for key, value in row_data.items()
                ])

                document = {
                    "content": content,

                    "metadata": {
                        "source": path.name,
                        "file_type": "excel",
                        "document_type": "data_dictionary",
                        "sheet_name": sheet.title,
                        "row_number": index + 1,
                        "file_path": str(path)
                    }
                }

                documents.append(document)

        return documents