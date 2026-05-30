import streamlit as st
from pathlib import Path
from app.rag.chain import RAGChain
from app.ingestion.ingest_pipeline import IngestPipeline


st.set_page_config(
    
    page_title="Software Architect RAG",
    page_icon="🧠",
    layout="wide"
)
if "rag" not in st.session_state:

    st.session_state.rag = RAGChain()
    if "messages" not in st.session_state:

        st.session_state.messages = []


st.title(
    """
    # 🧠 Software Architect RAG
    
    Plataforma inteligente de análisis técnico basada en Retrieval-Augmented Generation (RAG).
    """
)

st.markdown(
    """
    Chatbot técnico especializado en:
    
    - Arquitectura de software
    - Repositorios Git
    - Diagramas Draw.io
    - PDFs técnicos
    - Diccionarios de datos
    """
)
st.markdown("---")


st.sidebar.title("📂 Panel de Control")
uploaded_file = st.sidebar.file_uploader(
    "Subir documento técnico",
    type=[
        "pdf",
        "md",
        "xlsx",
        "drawio"
    ]
)
if uploaded_file:

    uploads_path = Path(
        "data/uploads"
    )

    uploads_path.mkdir(
        exist_ok=True
    )

    file_path = uploads_path / uploaded_file.name

    if "uploaded_documents" not in st.session_state:

        st.session_state.uploaded_documents = []

    with open(file_path, "wb") as f:

        f.write(
            uploaded_file.getbuffer()
        )

    st.sidebar.success(
        f"Archivo guardado: {uploaded_file.name}"
    )

    pipeline = IngestPipeline()

    pipeline.ingest_directory(
        str(uploads_path)
    )

    st.sidebar.success(
        "Documento indexado correctamente."
    )

    if (
        uploaded_file.name
        not in st.session_state.uploaded_documents
    ):

        st.session_state.uploaded_documents.append(
            uploaded_file.name
        )

st.sidebar.markdown("## 📚 Documentos cargados")
document_count = len(
    st.session_state.get(
        "uploaded_documents",
        []
    )
)

message_count = len(
    st.session_state.messages
)

estimated_chunks = (
    document_count * 5
)
st.sidebar.markdown("---")

st.sidebar.markdown(
    "## 📊 Métricas RAG"
)

st.sidebar.metric(
    "📄 Documentos",
    document_count
)

st.sidebar.metric(
    "💬 Conversaciones",
    message_count
)

st.sidebar.metric(
    "🧩 Chunks estimados",
    estimated_chunks
)

st.sidebar.success(
    "🟢 ChromaDB conectado"
)

if "uploaded_documents" in st.session_state:

    for document in st.session_state.uploaded_documents:

        extension = (
            document.split(".")[-1]
            .lower()
        )

        icon = "📄"

        if extension == "pdf":

            icon = "📕"

        elif extension == "xlsx":

            icon = "📊"

        elif extension == "drawio":

            icon = "🧠"

        elif extension == "md":

            icon = "📘"

        st.sidebar.markdown(
            f"{icon} {document}"
        )

        

st.sidebar.markdown("---")
if st.sidebar.button(
    "🗑️ Limpiar conversación"
):

    st.session_state.messages = []

    st.rerun()

st.sidebar.markdown(
    f"💬 Conversaciones: "
    f"{len(st.session_state.messages)}"
)


user_input = st.chat_input(
    "Haz una pregunta técnica..."
)


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            st.markdown("### 📚 Fuentes")

            for source in message["sources"]:

                source_name = source.get("source")

                line_start = source.get("line_start")
                if line_start is None:

                    continue

                line_end = source.get("line_end")

                sheet_name = source.get("sheet_name")

                row_number = source.get("row_number")

                text = f"- {source_name}"

                if sheet_name:

                    text += f" | Sheet: {sheet_name}"

                if row_number:

                    text += f" | Row: {row_number}"

                if line_start is not None:

                    text += (
                        f" | Fragment: "
                        f"{line_start}-{line_end}"
                    )

                st.markdown(text)


if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner(
            "🧠 Analizando arquitectura y recuperando contexto..."
        ):

            result = st.session_state.rag.ask(
                user_input
            )

            answer = result["answer"]

            sources = result["sources"]

            st.markdown(answer)

            if sources:

                st.markdown("### 📚 Fuentes")

                for source in sources:

                    source_name = source.get("source")

                    line_start = source.get("line_start")
                    if line_start is None:

                        continue

                    line_end = source.get("line_end")

                    sheet_name = source.get("sheet_name")

                    row_number = source.get("row_number")

                    text = f"- {source_name}"

                    if sheet_name:

                        text += f" | Sheet: {sheet_name}"

                    if row_number:

                        text += f" | Row: {row_number}"

                    if line_start is not None:

                        text += (
                            f" | Fragment: "
                            f"{line_start}-{line_end}"
                        )

                    st.markdown(text)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })
st.markdown("---")

st.caption(
    """
    Software Architect RAG • 
    Powered by OpenAI + ChromaDB + Streamlit
    """
)