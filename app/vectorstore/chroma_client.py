import uuid
from chromadb import PersistentClient



class ChromaService:

    def __init__(self):

        self.client = PersistentClient(
            path="./data/chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="demo_inventory_collection"
        )

    def add_documents(self, documents):

        for index, document in enumerate(documents):

            self.collection.add(
                ids=[str(uuid.uuid4())],

                embeddings=[
                    document["embedding"]
                ],

                documents=[
                    document["content"]
                ],

                metadatas=[
                    document["metadata"]
                ]
            )

    def search(self, query_embedding, top_k=5):

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        formatted_results = []

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):
            if distance > 1.2:
                continue
            formatted_results.append({
                "content": document,
                "metadata": metadata,
                "distance": distance
            })

        return formatted_results