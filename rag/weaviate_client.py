import weaviate
from dotenv import load_dotenv
load_dotenv()
import os
from weaviate.classes.init import Auth


client = weaviate.connect_to_weaviate_cloud(
    cluster_url=os.getenv("WEAVIATE_URL"),
    auth_credentials=Auth.api_key(
        os.getenv("WEAVIATE_API_KEY")
    ),
    skip_init_checks=True
)

print("Connected to the weaviate Successfully")
# client.close()