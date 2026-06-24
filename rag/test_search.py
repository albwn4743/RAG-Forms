from rag.search import search_forms
from rag.weaviate_client import client

while True:
    query = input("Enter the Query:")
    if query.lower()=='exit':
        client.close()
        break
    else:

        results = search_forms(query)
        for i, result in enumerate(results,start=1):
            # print(f"{i}")
            # print(f"\nDistance:{result.metadata.distance}")
            # print(f"{i}:"
            #       f"{result.properties['form_id']}")

            # print(f"Type: "
            #     f"{result.properties['type']}")
            
            # print(f"Description: "
            #     f"{result.properties['description']}")
            print(f"\n\n{result.properties}")
            

        