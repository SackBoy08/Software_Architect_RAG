from app.ingestion.ingest_pipeline import IngestPipeline
from app.ingestion.chunking.text_splitter import TextSplitter

from app.vectorstore.embeddings import EmbeddingService
from app.vectorstore.chroma_client import ChromaService


print("\n[STEP 1] Loading documents...\n")

pipeline = IngestPipeline()

documents = pipeline.ingest_directory("data")


print("\n[STEP 2] Chunking documents...\n")

splitter = TextSplitter()

chunked_documents = splitter.split_documents(documents)

print(f"Chunks created: {len(chunked_documents)}")


print("\n[STEP 3] Generating embeddings...\n")

embedding_service = EmbeddingService()

for document in chunked_documents:

    embedding = embedding_service.generate_embedding(
        document["content"]
    )

    document["embedding"] = embedding


print("\n[STEP 4] Storing in ChromaDB...\n")

chroma_service = ChromaService()

chroma_service.add_documents(chunked_documents)

print("\n[SUCCESS] Documents indexed successfully.\n")