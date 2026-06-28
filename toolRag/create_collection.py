from rag.weaviate_client import client
from weaviate.classes.config import Property, DataType

COLLECTION_NAME = "ToolLibrary"

if client.collections.exists(COLLECTION_NAME):
    client.collections.delete(COLLECTION_NAME)

client.collections.create(
    name=COLLECTION_NAME,
    vectorizer_config=None,
    properties=[
        Property(
            name="tool_name",
            data_type=DataType.TEXT
        ),
        Property(
            name="description",
            data_type=DataType.TEXT
        ),
        Property(
            name="source_file",
            data_type=DataType.TEXT
        ),
        Property(
            name="retrieval_text",
            data_type=DataType.TEXT
        ),
    ],
)

print("Collection created successfully.")

client.close()