import json
from pathlib import Path

forms_dir = Path("forms")

for form_file in forms_dir.glob("*.json"):
    with open(form_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    print(
        f"{data['name']} | "
        f"{data['type']}"
    )