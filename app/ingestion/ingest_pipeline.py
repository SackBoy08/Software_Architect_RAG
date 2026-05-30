from pathlib import Path

from app.ingestion.loaders.loader_factory import LoaderFactory
from app.ingestion.chunking.text_splitter import TextSplitter
from app.vectorstore.embeddings import EmbeddingService
from app.vectorstore.chroma_client import ChromaService


class IngestPipeline:

    SUPPORTED_EXTENSIONS = {
        ".md",
        ".xlsx",
        ".py",
        ".js",
        ".ts",
        ".java",
        ".sql",
        ".yaml",
        ".yml",
        ".json",
        ".drawio",
        ".xml",
        ".pdf"
    }

    def __init__(self):

        self.text_splitter = TextSplitter()

        self.embedding_generator = (
            EmbeddingService()
        )

        self.chroma_service = (
            ChromaService()
        )

    def ingest_directory(
        self,
        directory_path: str
    ):

        documents = []

        directory = Path(directory_path)

        for file_path in directory.rglob("*"):

            if not file_path.is_file():
                continue

            if (
                file_path.suffix.lower()
                not in self.SUPPORTED_EXTENSIONS
            ):
                continue

            try:

                loader = LoaderFactory.get_loader(
                    str(file_path)
                )

                loaded_documents = loader.load(
                    str(file_path)
                )

                documents.extend(
                    loaded_documents
                )

                print(
                    f"[INFO] Loaded: "
                    f"{file_path.name}"
                )

            except Exception as error:

                print(
                    f"[ERROR] "
                    f"{file_path.name}: {error}"
                )

        chunks = self.text_splitter.split_documents(
            documents
        )

        texts = [
            chunk["content"]
            for chunk in chunks
        ]

        embeddings = (
            self.embedding_generator
            .generate_embeddings(texts)
        )

        embedded_chunks = []

        for chunk, embedding in zip(
            chunks,
            embeddings
        ):

            chunk["embedding"] = embedding

            embedded_chunks.append(chunk)

        self.chroma_service.add_documents(
            embedded_chunks
        )

        print(
            "[SUCCESS] Documents indexed."
        )

        return embedded_chunks