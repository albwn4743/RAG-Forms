from rag.weaviate_client import client

try:
    client.collections.create(
        name="FormTemplate"
    )
    print("Collection Created")
except Exception as e:
    print(e)
finally:
    client.close()