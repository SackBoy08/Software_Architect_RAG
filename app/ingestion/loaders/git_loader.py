from pathlib import Path

from app.ingestion.loaders.base_loader import BaseLoader


class GitLoader(BaseLoader):

    SUPPORTED_EXTENSIONS = {
        ".py",
        ".js",
        ".ts",
        ".java",
        ".sql",
        ".yaml",
        ".yml",
        ".json",
        ".md"
    }

    IGNORED_DIRECTORIES = {
        ".git",
        "node_modules",
        "__pycache__",
        "venv",
        ".venv",
        "dist",
        "build"
    }

    def load(self, repository_path: str):

        repository = Path(repository_path)

        documents = []

        for file_path in repository.rglob("*"):

            if not file_path.is_file():
                continue

            if self._should_ignore(file_path):
                continue

            if file_path.suffix not in self.SUPPORTED_EXTENSIONS:
                continue

            try:

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    content = file.read()

                relative_path = file_path.relative_to(
                    repository
                )

                document = {
                    "content": content,

                    "metadata": {
                        "source": file_path.name,
                        "repository": repository.name,
                        "relative_path": str(relative_path),
                        "file_type": file_path.suffix,
                        "document_type": "source_code",
                        "file_path": str(file_path)
                    }
                }

                documents.append(document)

            except Exception as error:

                print(
                    f"[ERROR] No se pudo leer: {file_path}"
                )

                print(error)

        return documents

    def _should_ignore(self, file_path: Path):

        for part in file_path.parts:

            if part in self.IGNORED_DIRECTORIES:
                return True

        return False