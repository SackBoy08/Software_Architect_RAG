from app.ingestion.loaders.drawio_loader import DrawioLoader


loader = DrawioLoader()

documents = loader.load(
    "data/diagrams/arquitectura.drawio"
)


print("\nDOCUMENTOS GENERADOS:\n")


for document in documents:

    print(document)

    print("\n" + "=" * 80 + "\n")