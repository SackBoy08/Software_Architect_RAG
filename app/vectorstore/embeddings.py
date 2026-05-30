import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings


load_dotenv()


class EmbeddingService:

    def __init__(self):

        self.embedding_model = OpenAIEmbeddings(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate_embedding(self, text: str):

        return self.embedding_model.embed_query(text)

    def generate_embeddings(self, texts: list[str]):

        return self.embedding_model.embed_documents(texts)