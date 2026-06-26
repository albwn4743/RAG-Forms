import json
from pathlib import Path

from rag.form_analyzer import analyze_form
from rag.retrieval_builder import build_retrieval_text
from rag.embedding import embed_text
from rag.weaviate_client import client

collection = client.collections.get("FormTemplate")
forms_folder = Path("Genie_forms")
for file in forms_folder.glob("*.json"):
    form_id = file.stem
    print(f"Processing {form_id}")
    with open(file,"r",encoding="utf-8") as f:
        form = json.load(f)
    features = analyze_form(form)
    retrieval_text = build_retrieval_text(form_id,features)
    vector = embed_text(retrieval_text)

    collection.data.insert(
        properties={
            "form_id": form_id,
            "retrieval_text": retrieval_text,
            "control_count": len(
                features["control_types"]
            ),
            "workflow_count": len(
                features["workflow_names"]
            ),
            "trigger_count": len(
                features["trigger_names"]
            )
        },
        vector=vector
    )
    print(f"Indexed {form_id}")
client.close()