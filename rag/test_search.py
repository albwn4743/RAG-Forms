from rag.search import search_forms
from rag.weaviate_client import client

query = (
    "Create a contact form"
)
results = search_forms(query)
for i, result in enumerate(results,start=1):
    print(
        f"\n{i}. "
        f"{result.metadata}"
    )

    print(
        f"Type: "
        f"{result.properties['type']}"
    )

    print(
        f"Description: "
        f"{result.properties['description']}"
    )

client.close()