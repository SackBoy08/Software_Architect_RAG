from app.vectorstore.embeddings import EmbeddingService


embedding_service = EmbeddingService()

text = "customer_id is used for login validation"

embedding = embedding_service.generate_embedding(text)

print("\nEMBEDDING GENERATED:\n")

print(f"Vector length: {len(embedding)}")

print("\nFirst 10 values:\n")

print(embedding[:10])