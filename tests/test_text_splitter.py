from app.ingestion.ingest_pipeline import IngestPipeline
from app.ingestion.chunking.text_splitter import TextSplitter


pipeline = IngestPipeline()

documents = pipeline.ingest_directory("data")

splitter = TextSplitter()

chunked_documents = splitter.split_documents(documents)

print("\nCHUNKED DOCUMENTS:\n")

for chunk in chunked_documents:

    print(chunk)

    print("\n" + "=" * 80 + "\n")