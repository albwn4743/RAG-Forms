import json
from pathlib import Path
from rag.form_analyzer import analyze_form
from rag.retrieval_builder import build_retrieval_text
forms_folder = Path("Genie_forms")
for file in forms_folder.glob("*.json"):
    form_id = file.stem
    with open(
        file,
        "r",
        encoding="utf-8"
    ) as f:
        form = json.load(f)
    features = analyze_form(form)
    retrieval_text = build_retrieval_text(
        form_id,
        features
    )
    print("\n")
    print("=" * 80)
    print(retrieval_text)