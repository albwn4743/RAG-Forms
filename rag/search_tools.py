import json
from weaviate.classes.query import MetadataQuery
from rag.embedding import embed_text
from rag.weaviate_client import client


def search_tools(query: str, limit: int = 5):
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
            "category",
            "description",
            "tool_definition",
        ],
    )

    results = []

    for obj in response.objects:
        tool = json.loads(obj.properties["tool_definition"])

        results.append({
            "score": obj.metadata.score,
            "tool_name": obj.properties["tool_name"],
            "category": obj.properties["category"],
            "description": obj.properties["description"],
            "tool": tool,
        })

    return results


if __name__ == "__main__":
    try:
        while True:
            query = input("\nEnter Query (or 'exit'): ").strip()

            if query.lower() == "exit":
                break

            results = search_tools(query)

            if not results:
                print("\nNo matching tools found.")
                continue

            print("\n" + "=" * 80)

            for i, result in enumerate(results, 1):
                print(f"\nMatch {i}")
                print(f"Score       : {result['score']:.4f}")
                print(f"Tool Name   : {result['tool_name']}")
                print(f"Category    : {result['category']}")
                print(f"Description : {result['description']}")
                print("-" * 80)

    finally:
        client.close()