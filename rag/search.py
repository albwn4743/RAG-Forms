from rag.weaviate_client import client
from rag.embedding import embed_text


def search_forms(
    query: str,
    limit: int = 3
):
    collection = client.collections.get(
        "FormTemplate"
    )
    query_vector = embed_text(query)
    results = collection.query.near_vector(
        near_vector=query_vector,
        limit=limit
    )
    return results.objects