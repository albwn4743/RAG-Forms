from weaviate.classes.query import MetadataQuery
from rag.embedding import embed_text
from rag.weaviate_client import client


def search_tools(query: str, limit: int = 25) -> set[str]:
    collection = client.collections.get("ToolLibrary")

    query_vector = embed_text(query)

    response = collection.query.hybrid(
        query=query,
        vector=query_vector,
        alpha=0.7,
        limit=limit,
        return_metadata=MetadataQuery(score=True),
        return_properties=[
            "tool_name",
            "dependencies",
        ],
    )

    tool_names = set()

    for obj in response.objects:
        tool_names.add(obj.properties["tool_name"])
        tool_names.update(obj.properties.get("dependencies", []))

    return tool_names


if __name__ == "__main__":
    try:
        while True:
            query = input("\nEnter Query (or 'exit'): ").strip()

            if query.lower() == "exit":
                break

            tool_names = search_tools(query)

            if not tool_names:
                print("\nNo matching tools found.")
                continue

            print("\nRetrieved Tools:")
            for name in sorted(tool_names):
                print(f"- {name}")

    finally:
        client.close()