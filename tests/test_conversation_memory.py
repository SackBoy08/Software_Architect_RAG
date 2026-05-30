from app.rag.chain import RAGChain


rag = RAGChain()


pregunta_1 = """
¿Dónde se utiliza customer_id?
"""

resultado_1 = rag.ask(
    pregunta_1
)

print("\nPRIMERA RESPUESTA:\n")

print(
    resultado_1["answer"]
)

print("\n" + "=" * 80 + "\n")


pregunta_2 = """
¿Y qué componente se encarga de autenticación?
"""

resultado_2 = rag.ask(
    pregunta_2
)

print("\nSEGUNDA RESPUESTA:\n")

print(
    resultado_2["answer"]
)

print("\n" + "=" * 80 + "\n")