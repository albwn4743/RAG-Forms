from rag.weaviate_client import client
from weaviate.classes.query import MetadataQuery
from rag.embedding import embed_text
from rag.retrieve_template import retrieve_templates


def search_forms(query: str, limit: int = 3):
    collection = client.collections.get(
        "FormTemplate"
    )
    query_vector = embed_text(query)
    results = collection.query.near_vector(
        near_vector=query_vector,
        limit=limit,
        return_metadata=MetadataQuery(
            distance=True
        )
    )
    return results.objects
if __name__ == "__main__":
    try:
        query = input(
            "Enter Query: "
        )
        results = search_forms(query)
        template = retrieve_templates(
            results
        )
        print(f"\ntemplate:1\n{template[0]}")
        print(f"\ntemplate:2\n{template[1]}")
        print(f"\ntemplate:3\n{template[2]}")

    finally:
        client.close()