from app.ingestion.loaders.git_loader import GitLoader

from app.ingestion.chunking.text_splitter import TextSplitter

from app.vectorstore.embeddings import EmbeddingService
from app.vectorstore.chroma_client import ChromaService


class RepositoryPipeline:

    def __init__(self):

        self.loader = GitLoader()

        self.splitter = TextSplitter()

        self.embedding_service = EmbeddingService()

        self.chroma_service = ChromaService()

    def ingest_repository(self, repository_path: str):

        print("\n[STEP 1] Loading repository...\n")

        documents = self.loader.load(
            repository_path
        )

        print(
            f"[INFO] Documents loaded: {len(documents)}"
        )


        print("\n[STEP 2] Chunking repository...\n")

        chunked_documents = self.splitter.split_documents(
            documents
        )

        print(
            f"[INFO] Chunks created: {len(chunked_documents)}"
        )


        print("\n[STEP 3] Generating embeddings...\n")

        for document in chunked_documents:

            embedding = self.embedding_service.generate_embedding(
                document["content"]
            )

            document["embedding"] = embedding


        print("\n[STEP 4] Storing in ChromaDB...\n")

        self.chroma_service.add_documents(
            chunked_documents
        )


        print(
            "\n[SUCCESS] Repository indexed successfully.\n"
        )