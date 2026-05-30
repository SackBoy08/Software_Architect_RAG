from app.ingestion.loaders.git_loader import GitLoader


loader = GitLoader()

documents = loader.load(
    "data/repositories/backend_api"
)


print("\nDOCUMENTOS GENERADOS:\n")


for document in documents:

    print(document)

    print("\n" + "=" * 80 + "\n")