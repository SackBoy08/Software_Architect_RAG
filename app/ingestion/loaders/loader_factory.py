from pathlib import Path

from app.ingestion.loaders.markdown_loader import MarkdownLoader
from app.ingestion.loaders.excel_loader import ExcelLoader
from app.ingestion.loaders.git_loader import GitLoader
from app.ingestion.loaders.drawio_loader import DrawioLoader
from app.ingestion.loaders.pdf_loader import PDFLoader


class LoaderFactory:

    @staticmethod
    def get_loader(file_path: str):

        extension = Path(file_path).suffix.lower()

        loaders = {
            ".md": MarkdownLoader,
            ".xlsx": ExcelLoader,
            ".py": GitLoader,
            ".js": GitLoader,
            ".ts": GitLoader,
            ".java": GitLoader,
            ".sql": GitLoader,
            ".yaml": GitLoader,
            ".yml": GitLoader,
            ".json": GitLoader,
            ".drawio": DrawioLoader,
            ".xml": DrawioLoader,
            ".pdf": PDFLoader
        }

        loader_class = loaders.get(extension)

        if not loader_class:
            raise ValueError(f"No loader available for: {extension}")

        return loader_class()