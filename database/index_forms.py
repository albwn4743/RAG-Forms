import json
from pathlib import Path

from rag.weaviate_client import client
from rag.embedding import embed_text
from rag.form_text_builder import (
    build_retrieval_text
)
collection = client.collections.get(
    "FormTemplate"
)
forms_dir = Path("forms")
for form_file in forms_dir.glob("*.json"):
    with open(
        form_file,
        "r",
        encoding="utf-8"
    ) as f:
        form = json.load(f)
    retrieval_text = (
        build_retrieval_text(form)
    )
    vector = embed_text(
        retrieval_text
    )
    collection.data.insert(
        properties={
            "form_id":
                form["form_id"],
            "name":
                form["name"],
            "type":
                form["type"],
            "description":
                form["description"],
            "retrieval_text":
                retrieval_text
        },
        vector=vector
    )
    print(
        f"Indexed: {form['name']}"
    )

client.close()