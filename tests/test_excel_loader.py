from app.ingestion.loaders.excel_loader import ExcelLoader


loader = ExcelLoader()

documents = loader.load(
    "data/dictionaries/diccionario_datos.xlsx"
)


print("\nDOCUMENTOS GENERADOS:\n")


for document in documents:

    print(document)

    print("\n" + "=" * 80 + "\n")