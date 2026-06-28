from rag.weaviate_client import client

print(client.collections.list_all())

client.close()