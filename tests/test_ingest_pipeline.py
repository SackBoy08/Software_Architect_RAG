from app.ingestion.ingest_pipeline import IngestPipeline


pipeline = IngestPipeline()

documents = pipeline.ingest_directory("data")

print("\nDOCUMENTS LOADED:\n")

for document in documents:
    print(document)