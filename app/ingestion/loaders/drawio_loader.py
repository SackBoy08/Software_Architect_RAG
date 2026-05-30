from pathlib import Path

from lxml import etree

from app.ingestion.loaders.base_loader import BaseLoader


class DrawioLoader(BaseLoader):

    def load(self, file_path: str):

        path = Path(file_path)

        tree = etree.parse(str(path))

        root = tree.getroot()

        documents = []

        elements = root.findall(".//mxCell")

        extracted_texts = []
        nodes = {}

        for element in elements:

            element_id = element.attrib.get("id")

            value = element.attrib.get("value")

            if value:

                cleaned_value = (
                    value
                    .replace("&lt;", "<")
                    .replace("&gt;", ">")
                    .replace("&amp;", "&")
                )

                nodes[element_id] = cleaned_value

                extracted_texts.append(
                    cleaned_value
                )
        for element in elements:

            source = element.attrib.get("source")

            target = element.attrib.get("target")

            if source and target:

                source_name = nodes.get(source)

                target_name = nodes.get(target)

                if source_name and target_name:

                    relation_text = (
                        f"{source_name} se comunica con "
                        f"{target_name}"
                    )

                    extracted_texts.append(
                        relation_text
                    )

        content = "\n".join(extracted_texts)

        document = {
            "content": content,

            "metadata": {
                "source": path.name,
                "file_type": "drawio",
                "document_type": "architecture_diagram",
                "file_path": str(path)
            }
        }

        documents.append(document)

        return documents