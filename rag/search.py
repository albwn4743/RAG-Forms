from rag.weaviate_client import client
from weaviate.classes.query import MetadataQuery
from rag.retrieve_template import retrieve_templates
from rag.embedding import embed_text
DISTANCE_THRESHOLD = 0.70


def search_forms(query: str):

    collection = client.collections.get(
        "FormTemplate"
    )
    query_vector = embed_text(query)

    results = collection.query.hybrid(
    query=query,
    vector=query_vector,
    alpha=0.6,
    limit=3,
    query_properties=["retrieval_text"],
    return_metadata=MetadataQuery(
        distance=True,
        score=True
    )
)
    if not results.objects:
        return []

    filtered_results = []

    for result in results.objects:

        distance = result.metadata.distance

        if (
            distance is None or
            distance <= DISTANCE_THRESHOLD
        ):
            filtered_results.append(result)

    return filtered_results


if __name__ == "__main__":

    try:

        while True:

            query = input("Enter Query: ")

            results = search_forms(query)

            if not results:

                print("No matching template found")
                continue

            templates = retrieve_templates(results)

            for i, (result, template) in enumerate(
                zip(results, templates),
                start=1
            ):

                print("=" * 80)

                print(f"Match {i}")
                print(f"Form ID : {result.properties['form_id']}")

                print(f"Distance : {result.metadata.distance}")
                print(f"Hybrid Score : {result.metadata.score}")


                print("\nTemplate:\n")
                print(result.properties["retrieval_text"])
                # print(template)

                print("=" * 80)

    finally:
        client.close()