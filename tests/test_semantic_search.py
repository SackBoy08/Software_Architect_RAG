from app.vectorstore.embeddings import EmbeddingService
from app.vectorstore.chroma_client import ChromaService


consulta = "¿Dónde se utiliza customer_id?"


print("\n[PASO 1] Generando embedding de la consulta...\n")

embedding_service = EmbeddingService()

embedding_consulta = embedding_service.generate_embedding(
    consulta
)


print("[PASO 2] Buscando en ChromaDB...\n")

chroma_service = ChromaService()

resultados = chroma_service.search(
    embedding_consulta
)


print("\nRESULTADOS DE BÚSQUEDA:\n")

print(resultados)