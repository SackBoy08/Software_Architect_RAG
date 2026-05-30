import os

from dotenv import load_dotenv
from openai import OpenAI

from app.vectorstore.embeddings import (
    EmbeddingService
)

from app.vectorstore.chroma_client import (
    ChromaService
)


load_dotenv()


class RAGChain:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv(
                "OPENAI_API_KEY"
            )
        )

        self.embedding_service = (
            EmbeddingService()
        )

        self.chroma_service = (
            ChromaService()
        )

    def ask(
        self,
        question: str,
        conversation_history=""
    ):

        query_embedding = (
            self.embedding_service
            .generate_embedding(question)
        )

        results = self.chroma_service.search(
            query_embedding
        )

        context_parts = []

        sources = []

        for result in results:

            metadata = result["metadata"]

            formatted_context = f"""
            FUENTE: {metadata["source"]}
            TIPO: {metadata["document_type"]}

            CONTENIDO:
            {result["content"]}
            """

            context_parts.append(
                formatted_context
            )

            sources.append({

                "source": metadata.get(
                    "source"
                ),

                "line_start": metadata.get(
                    "line_start"
                ),

                "line_end": metadata.get(
                    "line_end"
                ),

                "sheet_name": metadata.get(
                    "sheet_name"
                ),

                "row_number": metadata.get(
                    "row_number"
                )
            })

        context = "\n\n".join(
            context_parts
        )

        prompt = f"""
        Eres un Arquitecto de Software Senior.

        Utiliza únicamente el contexto proporcionado.

        Cuando el contexto provenga de Excel o diccionarios
        de datos:

        - interpreta las hojas como tablas
        - relaciona campos repetidos entre hojas
        - identifica correctamente tablas y columnas
        - responde utilizando nombres de hojas y campos

        Si no existe suficiente información,
        responde:
        "No se encontró información suficiente en la base de conocimiento."

        HISTORIAL CONVERSACIÓN:
        {conversation_history}

        CONTEXTO:
        {context}

        PREGUNTA ACTUAL:
        {question}

        Responde considerando el historial conversacional
        como referencia principal para identificar entidades
        mencionadas previamente. 
        """   

        response = (
            self.client.chat.completions.create(

                model="gpt-4o-mini",

                messages=[

                    {
                        "role": "system",
                        "content": (
                            "Eres experto en "
                            "arquitectura de software."
                        )
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
        )

        answer = (
            response
            .choices[0]
            .message.content
        )

        unique_sources = []

        seen = set()

        for source in sources:

            source_key = (

                source.get("source"),

                source.get("line_start"),

                source.get("line_end"),

                source.get("sheet_name"),

                source.get("row_number")
            )

            if source_key not in seen:

                seen.add(source_key)

                unique_sources.append(
                    source
                )

        return {

            "answer": answer,

            "sources": unique_sources
        }