from app.ingestion.loaders.loader_factory import LoaderFactory


loader = LoaderFactory.get_loader("data/documents/test_doc.md")

documents = loader.load("data/documents/test_doc.md")

print(documents)