from rag.embedding import embed_text
from rag.weaviate_client import client

COLLECTION_NAME = "ToolLibrary"

collection = client.collections.get(COLLECTION_NAME)


while True:

    query = input("\nEnter Query: ")

    if query.lower() == "exit":
        break

    query_vector = embed_text(query)

    response = collection.query.near_vector(
        near_vector=query_vector,
        limit=5,
        return_metadata=["distance"]
    )

    print("\n==============================")

    for i, obj in enumerate(response.objects, 1):

        print(f"\nMatch {i}")

        print("Tool Name :", obj.properties["tool_name"])
        print("Description :", obj.properties["description"])
        print("Distance :", obj.metadata.distance)