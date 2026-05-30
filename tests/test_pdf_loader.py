from app.ingestion.loaders.pdf_loader import PDFLoader


loader = PDFLoader()

documents = loader.load(
    "data/documents/manual_tecnico.pdf"
)


print("\nDOCUMENTOS GENERADOS:\n")


for document in documents:

    print(document)

    print("\n" + "=" * 80 + "\n")