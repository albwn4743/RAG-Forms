from rag.weaviate_client import client

collection = client.collections.get(
    "FormTemplate"
)

response = (
    collection.query.fetch_objects(
        limit=20
    )
)

for obj in response.objects:
    print(
        obj.properties["name"]
    )
client.close()