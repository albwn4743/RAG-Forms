import json
from pathlib import Path

def load_template(form_id):

    path = Path("Genie_forms") / f"{form_id}.json"

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)