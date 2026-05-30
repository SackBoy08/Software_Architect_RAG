from app.rag.chain import RAGChain


rag = RAGChain()


pregunta = """Explica cómo se utiliza customer_id dentro del sistema,en qué archivos aparece y cómo está relacionado con la autenticación."""


resultado = rag.ask(pregunta)


print("\nRESPUESTA:\n")

print(resultado["answer"])


print("\nFUENTES:\n")

for fuente in resultado["sources"]:

    print(f"- {fuente}")