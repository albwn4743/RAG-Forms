from rag.weaviate_client import client

collection = client.collections.get("ToolLibrary")

print(collection.aggregate.over_all(total_count=True).total_count)