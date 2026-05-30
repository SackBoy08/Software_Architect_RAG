from pathlib import Path

from pypdf import PdfReader

from app.ingestion.loaders.base_loader import BaseLoader


class PDFLoader(BaseLoader):

    def load(self, file_path: str):

        path = Path(file_path)

        reader = PdfReader(str(path))

        extracted_pages = []

        for page_number, page in enumerate(reader.pages):

            text = page.extract_text()

            if not text:
                continue

            formatted_page = f"""
PÁGINA: {page_number + 1}

{text}
"""

            extracted_pages.append(
                formatted_page
            )

        content = "\n\n".join(extracted_pages)

        document = {
            "content": content,

            "metadata": {
                "source": path.name,
                "file_type": "pdf",
                "document_type": "technical_documentation",
                "file_path": str(path)
            }
        }

        return [document]