from pathlib import Path

from app.ingestion.loaders.base_loader import BaseLoader


class MarkdownLoader(BaseLoader):

    def load(self, file_path: str):

        path = Path(file_path)

        with open(path, "r", encoding="utf-8") as file:
            content = file.read()

        document = {
            "content": content,

            "metadata": {
                "source": path.name,
                "file_type": "markdown",
                "document_type": "documentation",
                "file_path": str(path)
            }
        }

        return [document]
