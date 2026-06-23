import json
from pathlib import Path

FORMS_DIR = Path("forms")
OUTPUT_DIR = Path("retrieval_docs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for form_file in FORMS_DIR.glob("*.json"):
    with open(form_file, "r", encoding="utf-8") as f:
        form = json.load(f)
    sections = []
    fields = []
    for section in form.get("sections", []):
        sections.append(section["name"])
        fields.extend(section.get("fields", []))
    retrieval_text = f"""
Form Name: {form['name']}
Type: {form['type']}
Description:
{form['description']}
Sections:
{chr(10).join(sections)}
Fields:
{chr(10).join(fields)}
Tags:
{chr(10).join(form['tags'])}
"""
    output_file = (
        OUTPUT_DIR /
        f"{form['form_id']}.txt"
    )

    output_file.write_text(
        retrieval_text.strip(),
        encoding="utf-8"
    )
print("Retrieval docs generated.")