from app.ingestion.repository_pipeline import RepositoryPipeline


pipeline = RepositoryPipeline()

pipeline.ingest_repository(
    "data/repositories/backend_api"
)