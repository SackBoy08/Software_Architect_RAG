from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextSplitter:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

    def split_documents(self, documents):

        chunked_documents = []

        for document in documents:

            chunks = self.splitter.split_text(
                document["content"]
            )

            for index, chunk in enumerate(chunks):
                start_position = (
                    index * 800
                )

                end_position = (
                    start_position + len(chunk)
                )


                chunked_document = {
                    "content": chunk,

                    "metadata": {
                        **document["metadata"],
                        "chunk_index": index,
                        "line_start": start_position,

                        "line_end": end_position
                    }
                }

                chunked_documents.append(chunked_document)

        return chunked_documents