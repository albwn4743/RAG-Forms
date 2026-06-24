from rag.weaviate_client import client

collection_name = "FormTemplate"

try:
    existing = client.collections.list_all()
    if collection_name not in existing:
        client.collections.create(
            name=collection_name
        )
        print(f"{collection_name} collection created")
    else:
        print(f"{collection_name} collection already exists")
finally:
    client.close()